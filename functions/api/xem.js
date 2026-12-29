// Cloudflare Pages Function: POST /api/xem
// Đếm lượt xem trang: cộng số theo ngày, trang, ngôn ngữ, nguồn dẫn tới, quốc gia, loại máy.
// Không lưu từng lượt, không lưu IP, không cookie, không mã nhận ra người xem.
// «vao» = lượt truy cập: trang đầu tiên của một phiên duyệt web (trình duyệt tự nhớ, không gửi gì để nhận ra máy).
// Đếm lỗi thì thôi: trang vẫn hiện bình thường. Xem số: Google Sheet (qua /api/luot-tai), bảng D1 luot_xem.

const BOT = /bot|crawl|spider|slurp|preview|facebookexternalhit|curl|wget|python|monitor|headless|lighthouse/i;
const TRONG = () => new Response(null, { status: 204, headers: { 'Cache-Control': 'no-store' } });

// '/en/index.html' -> '/en/', '/mua.html' -> '/mua'. Trả '' khi không phải đường dẫn trang của website.
function chuanTrang(t) {
  const s = String(t || '');
  if (!/^\/[a-z0-9/_.-]{0,80}$/.test(s) || s.includes('..') || /^\/(beta|api)/.test(s)) return '';
  return s.replace(/(^|\/)index(\.html)?$/, '$1').replace(/\.html$/, '');
}

export async function onRequestPost(context) {
  const { request, env } = context;
  try {
    const url = new URL(request.url);
    const ua = request.headers.get('User-Agent') || '';
    if (!env.DB || !ua || BOT.test(ua)) return TRONG();
    // Chỉ nhận từ chính website này
    if ((request.headers.get('Origin') || '') !== url.origin) return TRONG();
    const chu = await request.text();
    if (chu.length > 400) return TRONG();
    const d = JSON.parse(chu);
    const trang = chuanTrang(d.t);
    if (!trang) return TRONG();
    // Trang phải có thật, để bảng không đầy địa chỉ bịa
    const co = await env.ASSETS.fetch(new URL(trang, url));
    if (!co.ok) return TRONG();

    const r = String(d.r || '').toLowerCase();
    const nguon = /^[a-z0-9][a-z0-9._-]{0,59}$/.test(r) ? r : '';
    const may = /mobi|android|iphone|ipad/i.test(ua) ? 'dien_thoai' : 'may_tinh';
    const quocGia = String((request.cf || {}).country || '').slice(0, 2);
    const ngay = new Date(Date.now() + 7 * 3600 * 1000).toISOString().slice(0, 10); // giờ Việt Nam
    const ngonNgu = /^\/en(\/|$)/.test(trang) ? 'en' : 'vi';
    context.waitUntil(ghi(env.DB, [ngay, trang, ngonNgu, nguon, quocGia, may, d.v === 1 ? 1 : 0])
      .catch((e) => console.error('luot_xem', e)));
  } catch (_) { /* tin hỏng: bỏ qua */ }
  return TRONG();
}

async function ghi(db, o) {
  await db.prepare(
    `CREATE TABLE IF NOT EXISTS luot_xem (
       ngay TEXT NOT NULL, trang TEXT NOT NULL, ngon_ngu TEXT NOT NULL, nguon TEXT NOT NULL,
       quoc_gia TEXT NOT NULL, may TEXT NOT NULL, xem INTEGER NOT NULL DEFAULT 0, vao INTEGER NOT NULL DEFAULT 0,
       PRIMARY KEY (ngay, trang, ngon_ngu, nguon, quoc_gia, may))`
  ).run();
  await db.prepare(
    `INSERT INTO luot_xem (ngay, trang, ngon_ngu, nguon, quoc_gia, may, xem, vao) VALUES (?1, ?2, ?3, ?4, ?5, ?6, 1, ?7)
     ON CONFLICT (ngay, trang, ngon_ngu, nguon, quoc_gia, may) DO UPDATE SET xem = xem + 1, vao = vao + ?7`
  ).bind(...o).run();
}
