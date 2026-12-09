// Cloudflare Pages Function: /api/dat-mua (B-05, trang Đặt mua).
// GET:  danh sách gói đang bán (hỏi máy chủ giấy phép, nhớ 60 giây). Chưa mở bán thì { mo_ban: false, goi: [] }.
// POST: đặt hàng → máy chủ ghi đơn chờ chuyển khoản, trả số tiền, tài khoản, nội dung chuyển khoản (mã đơn), ảnh QR.
// Chống phá như /api/subscribe: Turnstile + giới hạn tốc độ theo IP (băm) + ô bẫy + kiểm tra nguồn gửi.
// Biến môi trường: MAY_CHU_URL (Secret: địa chỉ máy chủ giấy phép), TURNSTILE_SECRET, DB (D1), IP_SALT (tuỳ chọn),
// KHOA_WEB (Secret, bắt buộc để máy chủ nhận đơn: trùng Thuộc tính KHOA_WEB của máy chủ). D1 chỉ giữ IP đã băm và giờ, không giữ email.

const EMAIL_RE = /^[^\s@]{1,64}@[^\s@.]+(\.[^\s@.]+)+$/;
const GOI_RE = /^[a-z0-9_-]{1,20}$/;
const LANGS = ['vi', 'en'];
const MAX_BODY = 4096;
const WINDOW_MIN = 10;
const MAX_PER_WINDOW = 5;
const QR_GOC = 'https://img.vietqr.io/image/';
// B-29: phiên bản Điều khoản và Quyền riêng tư khách đã tích đồng ý (trang Đặt mua gửi); máy chủ ghi vào cột DongY của đơn.
const BAN_DONG_Y_RE = /^dk-\d{4}-\d{2}-\d{2}_rt-\d{4}-\d{2}-\d{2}$/;
// Mã lỗi của máy chủ → mã lỗi trang web, mã HTTP.
const LOI = {
  chua_mo_ban: ['not_open', 409], goi_sai: ['invalid_plan', 400], email_sai: ['invalid_email', 400],
  nhieu_don_cho: ['too_many_pending', 429], qua_tai: ['busy', 429], khoa_sai: ['not_configured', 503],
};

let tableReady = false;
async function ensureTable(db) {
  if (tableReady) return;
  await db.prepare('CREATE TABLE IF NOT EXISTS dat_mua_luot (id INTEGER PRIMARY KEY AUTOINCREMENT, ip_bam TEXT NOT NULL, thoi_gian TEXT NOT NULL)').run();
  await db.prepare('CREATE INDEX IF NOT EXISTS idx_dat_mua_ip_time ON dat_mua_luot (ip_bam, thoi_gian)').run();
  tableReady = true;
}

function json(obj, status = 200, extra = {}) {
  return new Response(JSON.stringify(obj), {
    status,
    headers: { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store', ...extra },
  });
}

async function sha256Hex(text) {
  const buf = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(text));
  return [...new Uint8Array(buf)].map((b) => b.toString(16).padStart(2, '0')).join('');
}

// Máy chủ Apps Script trả lời bằng chuyển hướng 302 sang trang kết quả; fetch tự theo (đổi sang GET).
async function hoiMayChu(env, v) {
  const r = await fetch(env.MAY_CHU_URL, {
    method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(v), redirect: 'follow',
  });
  if (!r.ok) throw new Error('http ' + r.status);
  return r.json();
}

function chu(x, dai) { return typeof x === 'string' ? x.slice(0, dai) : ''; }
function so(x) { const n = Number(x); return Number.isSafeInteger(n) && n > 0 ? n : 0; }

function goiSach(g) {
  if (!g || !GOI_RE.test(String(g.ma))) return null;
  const o = { ma: String(g.ma), ten: chu(g.ten, 80), ten_en: chu(g.ten_en, 80), thang: so(g.thang), so_may: so(g.so_may), gia: so(g.gia) };
  return o.thang && o.so_may && o.gia ? o : null;
}

export async function onRequestGet({ request, env, waitUntil }) {
  if (!env.MAY_CHU_URL) return json({ ok: true, mo_ban: false, goi: [] });
  const key = new Request(new URL('/api/dat-mua', request.url).toString());
  const cache = caches.default;
  const hit = await cache.match(key);
  if (hit) return hit;
  let r;
  try { r = await hoiMayChu(env, { hanh_dong: 'goi_ban' }); } catch (_) { return json({ ok: false, error: 'server_unavailable' }, 502); }
  const goi = r && r.ok && r.mo_ban && Array.isArray(r.goi) ? r.goi.map(goiSach).filter(Boolean) : [];
  const res = json({ ok: true, mo_ban: goi.length > 0, goi }, 200, { 'Cache-Control': 'public, max-age=60' });
  waitUntil(cache.put(key, res.clone()));
  return res;
}

export async function onRequestPost({ request, env }) {
  if (!env.DB || !env.TURNSTILE_SECRET || !env.MAY_CHU_URL) return json({ ok: false, error: 'not_configured' }, 503);

  // Chỉ nhận từ chính trang web này
  const origin = request.headers.get('Origin');
  if (origin) {
    let same = false;
    try { same = new URL(origin).host === new URL(request.url).host; } catch (_) { /* không hợp lệ */ }
    if (!same) return json({ ok: false, error: 'forbidden' }, 403);
  }
  if (!(request.headers.get('Content-Type') || '').includes('application/json')) {
    return json({ ok: false, error: 'bad_request' }, 415);
  }

  const raw = await request.text();
  if (raw.length > MAX_BODY) return json({ ok: false, error: 'too_large' }, 413);
  let body;
  try { body = JSON.parse(raw); } catch (_) { return json({ ok: false, error: 'bad_request' }, 400); }
  if (!body || typeof body !== 'object') return json({ ok: false, error: 'bad_request' }, 400);

  // Ô bẫy: người thật không điền. Trả lỗi chung để bot không biết.
  if (typeof body.website === 'string' && body.website !== '') return json({ ok: false, error: 'bad_request' }, 400);

  const goi = typeof body.goi === 'string' ? body.goi : '';
  if (!GOI_RE.test(goi)) return json({ ok: false, error: 'invalid_plan' }, 400);
  const email = typeof body.email === 'string' ? body.email.trim().toLowerCase() : '';
  if (email.length > 254 || !EMAIL_RE.test(email)) return json({ ok: false, error: 'invalid_email' }, 400);
  const ten = chu(body.ten, 100).trim(), dienThoai = chu(body.dien_thoai, 30).trim();
  const lang = LANGS.includes(body.lang) ? body.lang : 'vi';
  if (body.consent !== true) return json({ ok: false, error: 'consent_required' }, 400);
  const token = typeof body.token === 'string' ? body.token : '';
  if (!token || token.length > 2048) return json({ ok: false, error: 'turnstile_failed' }, 400);

  const ip = request.headers.get('CF-Connecting-IP') || '';
  const ipHash = await sha256Hex(`${env.IP_SALT || env.TURNSTILE_SECRET}:${ip}`);
  await ensureTable(env.DB);
  const since = new Date(Date.now() - WINDOW_MIN * 60 * 1000).toISOString();
  const row = await env.DB.prepare('SELECT COUNT(*) AS n FROM dat_mua_luot WHERE ip_bam = ? AND thoi_gian > ?').bind(ipHash, since).first();
  if (row && row.n >= MAX_PER_WINDOW) return json({ ok: false, error: 'rate_limited' }, 429, { 'Retry-After': String(WINDOW_MIN * 60) });

  // Xác minh Turnstile
  const form = new FormData();
  form.append('secret', env.TURNSTILE_SECRET);
  form.append('response', token);
  if (ip) form.append('remoteip', ip);
  let verdict;
  try {
    const r = await fetch('https://challenges.cloudflare.com/turnstile/v0/siteverify', { method: 'POST', body: form });
    verdict = await r.json();
  } catch (_) {
    return json({ ok: false, error: 'verify_unavailable' }, 502);
  }
  if (!verdict || verdict.success !== true) return json({ ok: false, error: 'turnstile_failed' }, 400);

  // Ghi lượt trước khi hỏi máy chủ: lượt lỗi cũng tính vào giới hạn. Dọn lượt cũ hơn 1 ngày (chỉ cần cho giới hạn).
  await env.DB.prepare('INSERT INTO dat_mua_luot (ip_bam, thoi_gian) VALUES (?, ?)').bind(ipHash, new Date().toISOString()).run();
  await env.DB.prepare('DELETE FROM dat_mua_luot WHERE thoi_gian < ?').bind(new Date(Date.now() - 86400000).toISOString()).run();

  const banDongY = typeof body.ban_dong_y === 'string' && BAN_DONG_Y_RE.test(body.ban_dong_y) ? body.ban_dong_y : '';
  const v = { hanh_dong: 'dat_hang', goi, email, ten, dien_thoai: dienThoai, ngon_ngu: lang, ban_dong_y: banDongY };
  if (env.KHOA_WEB) v.khoa_web = env.KHOA_WEB;
  let r;
  try { r = await hoiMayChu(env, v); } catch (_) { return json({ ok: false, error: 'server_unavailable' }, 502); }
  if (!r || r.ok !== true) {
    const [error, status] = (r && LOI[r.loi]) || ['server_error', 502];
    return json({ ok: false, error }, status);
  }
  const qr = typeof r.qr === 'string' && r.qr.startsWith(QR_GOC) ? r.qr : '';
  return json({
    ok: true, ma_don: chu(r.ma_don, 30), so_tien: so(r.so_tien), noi_dung: chu(r.noi_dung, 30),
    ten_goi: chu(r.ten_goi, 80), ten_goi_en: chu(r.ten_goi_en, 80), thang: so(r.thang), so_may: so(r.so_may),
    ngan_hang: chu(r.ngan_hang, 20), so_tai_khoan: chu(r.so_tai_khoan, 20), ten_tai_khoan: chu(r.ten_tai_khoan, 80), qr,
  });
}

// Mọi phương thức khác
export function onRequest() {
  return json({ ok: false, error: 'method_not_allowed' }, 405, { Allow: 'GET, POST' });
}
