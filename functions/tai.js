// Cloudflare Pages Function: GET /tai
// Đếm lượt bấm tải (tổng theo ngày và từng lượt: giờ, quốc gia, tỉnh/thành ước lượng, trang web dẫn tới),
// rồi chuyển hướng tới bộ cài. Không lưu IP, cookie hay thông tin máy. Dùng chung D1 (binding DB) với biểu mẫu góp ý.
// Đếm lỗi thì vẫn cho tải: không bao giờ chặn người dùng vì bộ đếm.
// Xem số: Google Sheet (xem /api/luot-tai) hoặc D1 Console, bảng luot_tai và luot_tai_chi_tiet.

const TEP_MOI_NHAT = 'https://dl.tcdcad.com/TCD_CAD_Setup_Latest.exe'; // dự phòng khi không đọc được version.json
const BOT = /bot|crawl|spider|slurp|preview|facebookexternalhit|curl|wget|python|monitor/i;

async function dem({ request, env }) {
  const url = new URL(request.url);
  let phienBan = '';
  try {
    const r = await env.ASSETS.fetch(new URL('/version.json', url));
    phienBan = String((await r.json()).version || '').slice(0, 20);
  } catch (_) { /* không đọc được thì để trống */ }
  const ngonNgu = url.searchParams.get('l') === 'en' ? 'en' : 'vi';
  // Giờ Việt Nam (UTC+7)
  const gioVN = new Date(Date.now() + 7 * 3600 * 1000).toISOString();
  const ngay = gioVN.slice(0, 10);
  const thoiGian = `${ngay} ${gioVN.slice(11, 19)}`;

  await env.DB.prepare(
    `CREATE TABLE IF NOT EXISTS luot_tai (
       ngay TEXT NOT NULL, phien_ban TEXT NOT NULL, ngon_ngu TEXT NOT NULL,
       so INTEGER NOT NULL DEFAULT 0, PRIMARY KEY (ngay, phien_ban, ngon_ngu))`
  ).run();
  await env.DB.prepare(
    `INSERT INTO luot_tai (ngay, phien_ban, ngon_ngu, so) VALUES (?1, ?2, ?3, 1)
     ON CONFLICT (ngay, phien_ban, ngon_ngu) DO UPDATE SET so = so + 1`
  ).bind(ngay, phienBan, ngonNgu).run();

  // Từng lượt. Vị trí do Cloudflare ước lượng sẵn (request.cf), không lưu IP.
  const cf = request.cf || {};
  const chu = (v) => String(v || '').slice(0, 60);
  const r = (url.searchParams.get('r') || '').toLowerCase();
  const nguon = /^[a-z0-9][a-z0-9._-]{0,59}$/.test(r) ? r : ''; // chỉ nhận tên miền hoặc utm_source

  await env.DB.prepare(
    `CREATE TABLE IF NOT EXISTS luot_tai_chi_tiet (
       id INTEGER PRIMARY KEY AUTOINCREMENT, thoi_gian TEXT NOT NULL, phien_ban TEXT NOT NULL,
       ngon_ngu TEXT NOT NULL, quoc_gia TEXT NOT NULL, tinh TEXT NOT NULL, thanh_pho TEXT NOT NULL,
       nguon TEXT NOT NULL)`
  ).run();
  await env.DB.prepare(
    `INSERT INTO luot_tai_chi_tiet (thoi_gian, phien_ban, ngon_ngu, quoc_gia, tinh, thanh_pho, nguon)
     VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7)`
  ).bind(thoiGian, phienBan, ngonNgu, chu(cf.country), chu(cf.region), chu(cf.city), nguon).run();
}

// Chuyển tới tệp đúng số bản trong version.json. Tệp có số bản không bao giờ bị ghi đè, nên bộ đệm Cloudflare
// luôn đúng, và trang tải (số bản, SHA-256) đổi cùng lúc với tệp khách nhận. Không nhận địa chỉ từ người gọi.
// Có `file` (tệp nén .zip gồm bộ cài và lối tắt hướng dẫn, hoặc bộ cài .exe) đúng số bản thì chuyển tới tệp đó;
// không có thì tới bộ cài .exe như trước.
async function tepTheoBan(request, env) {
  try {
    const r = await env.ASSETS.fetch(new URL('/version.json', request.url));
    const j = await r.json();
    const v = String(j.version || '');
    if (/^\d+\.\d+\.\d+$/.test(v)) {
      const f = String(j.file || '');
      if (f === `TCD_CAD_Setup_${v}.zip` || f === `TCD_CAD_Setup_${v}.exe`) return `https://dl.tcdcad.com/${f}`;
      return `https://dl.tcdcad.com/TCD_CAD_Setup_${v}.exe`;
    }
  } catch (_) { /* dùng tệp mới nhất */ }
  return TEP_MOI_NHAT;
}

export async function onRequest(context) {
  const { request, env } = context;
  if (request.method !== 'GET' && request.method !== 'HEAD') {
    return new Response(null, { status: 405, headers: { Allow: 'GET, HEAD' } });
  }
  const ua = request.headers.get('User-Agent') || '';
  if (request.method === 'GET' && env.DB && ua && !BOT.test(ua)) {
    context.waitUntil(dem(context).catch((e) => console.error('luot_tai', e)));
  }
  const tep = await tepTheoBan(request, env);
  return new Response(null, { status: 302, headers: { Location: tep, 'Cache-Control': 'no-store' } });
}
