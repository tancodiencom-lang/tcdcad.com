// Cloudflare Pages Function: POST /api/subscribe
// Ghi email vào D1 (binding tên DB). Chống spam bằng Turnstile + giới hạn tốc độ + ô bẫy.
// Biến môi trường cần có:  TURNSTILE_SECRET (Secret),  IP_SALT (Secret, tuỳ chọn nhưng nên có)

const EMAIL_RE = /^[^\s@]{1,64}@[^\s@.]+(\.[^\s@.]+)+$/;
const GOI = ['free', 'pro', 'max'];
const LANGS = ['vi', 'en'];
const MAX_BODY = 4096;      // byte
const WINDOW_MIN = 10;      // cửa sổ giới hạn tốc độ (phút)
const MAX_PER_WINDOW = 5;   // số lần tối đa / IP / cửa sổ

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

  // Ô bẫy: người thật không điền. Trả "ok" để bot không biết.
  if (typeof body.website === 'string' && body.website !== '') return json({ ok: true });

  const email = typeof body.email === 'string' ? body.email.trim().toLowerCase() : '';
  if (email.length > 254 || !EMAIL_RE.test(email)) return json({ ok: false, error: 'invalid_email' }, 400);
  if (!GOI.includes(body.goi)) return json({ ok: false, error: 'invalid_plan' }, 400);
  const lang = LANGS.includes(body.lang) ? body.lang : 'vi';
  if (body.consent !== true) return json({ ok: false, error: 'consent_required' }, 400);
  const token = typeof body.token === 'string' ? body.token : '';
  if (!token || token.length > 2048) return json({ ok: false, error: 'turnstile_failed' }, 400);

  const ip = request.headers.get('CF-Connecting-IP') || '';
  const ipHash = await sha256Hex(`${env.IP_SALT || env.TURNSTILE_SECRET}:${ip}`);

  // Giới hạn tốc độ đơn giản dựa trên bảng waitlist
  const since = new Date(Date.now() - WINDOW_MIN * 60 * 1000).toISOString();
  const row = await env.DB.prepare('SELECT COUNT(*) AS n FROM waitlist WHERE ip_bam = ? AND thoi_gian > ?')
    .bind(ipHash, since).first();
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

  // Ghi (đăng ký lại cùng email + gói chỉ cập nhật thời gian)
  await env.DB.prepare(
    `INSERT INTO waitlist (email, goi, ngon_ngu, dong_y, thoi_gian, ip_bam)
     VALUES (?, ?, ?, 1, ?, ?)
     ON CONFLICT(email, goi) DO UPDATE SET ngon_ngu = excluded.ngon_ngu, dong_y = 1,
       thoi_gian = excluded.thoi_gian, ip_bam = excluded.ip_bam`
  ).bind(email, body.goi, lang, new Date().toISOString(), ipHash).run();

  return json({ ok: true });
}

// Mọi phương thức khác
export function onRequest() {
  return json({ ok: false, error: 'method_not_allowed' }, 405, { Allow: 'POST' });
}
