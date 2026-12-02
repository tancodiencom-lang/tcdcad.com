// Cloudflare Pages Function: POST /api/feedback
// Nhận góp ý / báo lỗi / yêu cầu về dữ liệu cá nhân, ghi vào D1 (binding DB, bảng phan_hoi).
// Cùng cách chống spam với /api/subscribe: Turnstile + giới hạn tốc độ + ô bẫy + kiểm tra nguồn gửi.
// Bảng tự được tạo ở lần gọi đầu (CREATE TABLE IF NOT EXISTS), không cần chạy SQL tay.

const EMAIL_RE = /^[^\s@]{1,64}@[^\s@.]+(\.[^\s@.]+)+$/;
const LOAI = ['gop_y', 'bao_loi', 'du_lieu'];
const LANGS = ['vi', 'en'];
const MAX_BODY = 8192;
const MIN_MSG = 5;
const MAX_MSG = 2000;
const WINDOW_MIN = 10;
const MAX_PER_WINDOW = 5;

let tableReady = false;
async function ensureTable(db) {
  if (tableReady) return;
  await db.prepare(
    `CREATE TABLE IF NOT EXISTS phan_hoi (
       id INTEGER PRIMARY KEY AUTOINCREMENT,
       loai TEXT NOT NULL,
       noi_dung TEXT NOT NULL,
       email TEXT,
       ngon_ngu TEXT NOT NULL,
       dong_y INTEGER NOT NULL DEFAULT 1,
       thoi_gian TEXT NOT NULL,
       ip_bam TEXT,
       trang_thai TEXT NOT NULL DEFAULT 'moi'
     )`
  ).run();
  await db.prepare('CREATE INDEX IF NOT EXISTS idx_phan_hoi_ip_time ON phan_hoi (ip_bam, thoi_gian)').run();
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

export async function onRequestPost({ request, env }) {
  if (!env.DB || !env.TURNSTILE_SECRET) return json({ ok: false, error: 'not_configured' }, 503);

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

  if (typeof body.website === 'string' && body.website !== '') return json({ ok: true }); // ô bẫy

  const noiDung = typeof body.noi_dung === 'string' ? body.noi_dung.trim() : '';
  if (noiDung.length < MIN_MSG || noiDung.length > MAX_MSG) return json({ ok: false, error: 'invalid_message' }, 400);
  if (!LOAI.includes(body.loai)) return json({ ok: false, error: 'invalid_type' }, 400);
  let email = typeof body.email === 'string' ? body.email.trim().toLowerCase() : '';
  if (email && (email.length > 254 || !EMAIL_RE.test(email))) return json({ ok: false, error: 'invalid_email' }, 400);
  if (!email) email = null;
  const lang = LANGS.includes(body.lang) ? body.lang : 'vi';
  if (body.consent !== true) return json({ ok: false, error: 'consent_required' }, 400);
  const token = typeof body.token === 'string' ? body.token : '';
  if (!token || token.length > 2048) return json({ ok: false, error: 'turnstile_failed' }, 400);

  const ip = request.headers.get('CF-Connecting-IP') || '';
  const ipHash = await sha256Hex(`${env.IP_SALT || env.TURNSTILE_SECRET}:${ip}`);

  await ensureTable(env.DB);
  const since = new Date(Date.now() - WINDOW_MIN * 60 * 1000).toISOString();
  const row = await env.DB.prepare('SELECT COUNT(*) AS n FROM phan_hoi WHERE ip_bam = ? AND thoi_gian > ?').bind(ipHash, since).first();
  if (row && row.n >= MAX_PER_WINDOW) return json({ ok: false, error: 'rate_limited' }, 429, { 'Retry-After': String(WINDOW_MIN * 60) });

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

  await env.DB.prepare(
    'INSERT INTO phan_hoi (loai, noi_dung, email, ngon_ngu, dong_y, thoi_gian, ip_bam) VALUES (?, ?, ?, ?, 1, ?, ?)'
  ).bind(body.loai, noiDung, email, lang, new Date().toISOString(), ipHash).run();

  return json({ ok: true });
}

export function onRequest() {
  return json({ ok: false, error: 'method_not_allowed' }, 405, { Allow: 'POST' });
}
