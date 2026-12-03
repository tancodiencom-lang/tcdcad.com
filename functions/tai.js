// Cloudflare Pages Function: GET /tai
// Đếm lượt bấm tải theo ngày, ngôn ngữ trang và phiên bản, rồi chuyển hướng tới bộ cài.
// Không lưu IP, cookie hay thông tin máy. Dùng chung D1 (binding DB) với biểu mẫu góp ý.
// Đếm lỗi thì vẫn cho tải: không bao giờ chặn người dùng vì bộ đếm.
// Xem số: Cloudflare > D1 > Console, chạy:  SELECT * FROM luot_tai ORDER BY ngay DESC;

const TEP = 'https://dl.tcdcad.com/TCD_CAD_Setup_Latest.exe'; // cố định, không nhận địa chỉ từ người gọi
const BOT = /bot|crawl|spider|slurp|preview|facebookexternalhit|curl|wget|python|monitor/i;

async function dem({ request, env }) {
  const url = new URL(request.url);
  let phienBan = '';
  try {
    const r = await env.ASSETS.fetch(new URL('/version.json', url));
    phienBan = String((await r.json()).version || '').slice(0, 20);
  } catch (_) { /* không đọc được thì để trống */ }
  const ngonNgu = url.searchParams.get('l') === 'en' ? 'en' : 'vi';
  // Ngày theo giờ Việt Nam (UTC+7)
  const ngay = new Date(Date.now() + 7 * 3600 * 1000).toISOString().slice(0, 10);

  await env.DB.prepare(
    `CREATE TABLE IF NOT EXISTS luot_tai (
       ngay TEXT NOT NULL, phien_ban TEXT NOT NULL, ngon_ngu TEXT NOT NULL,
       so INTEGER NOT NULL DEFAULT 0, PRIMARY KEY (ngay, phien_ban, ngon_ngu))`
  ).run();
  await env.DB.prepare(
    `INSERT INTO luot_tai (ngay, phien_ban, ngon_ngu, so) VALUES (?1, ?2, ?3, 1)
     ON CONFLICT (ngay, phien_ban, ngon_ngu) DO UPDATE SET so = so + 1`
  ).bind(ngay, phienBan, ngonNgu).run();
}

export function onRequest(context) {
  const { request, env } = context;
  if (request.method !== 'GET' && request.method !== 'HEAD') {
    return new Response(null, { status: 405, headers: { Allow: 'GET, HEAD' } });
  }
  const ua = request.headers.get('User-Agent') || '';
  if (request.method === 'GET' && env.DB && ua && !BOT.test(ua)) {
    context.waitUntil(dem(context).catch((e) => console.error('luot_tai', e)));
  }
  return new Response(null, { status: 302, headers: { Location: TEP, 'Cache-Control': 'no-store' } });
}
