// Cloudflare Pages Function: GET /api/luot-tai
// Trả số lượt tải và lượt xem trang cho bảng tính báo cáo. Bắt buộc có mật khẩu:
// biến bí mật MA_BAO_CAO (đặt trên Cloudflare, không ghi vào kho) gửi qua header Authorization: Bearer ...
// Chỉ đọc: số tổng theo ngày và danh sách từng lượt (không có IP hay thông tin cá nhân).

const HEADERS = { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store', 'X-Robots-Tag': 'noindex' };
const tra = (obj, status = 200) => new Response(JSON.stringify(obj), { status, headers: HEADERS });

async function bam(text) {
  return new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(text)));
}

export async function onRequestGet({ request, env }) {
  // Mật khẩu ngắn hơn 20 ký tự coi như chưa cấu hình
  if (!env.DB || !env.MA_BAO_CAO || env.MA_BAO_CAO.length < 20) return tra({ ok: false, error: 'not_configured' }, 503);

  const gui = (request.headers.get('Authorization') || '').replace(/^Bearer\s+/i, '');
  const [a, b] = await Promise.all([bam(gui), bam(env.MA_BAO_CAO)]);
  let khac = 0;
  for (let i = 0; i < a.length; i++) khac |= a[i] ^ b[i];
  if (khac !== 0) return tra({ ok: false, error: 'unauthorized' }, 401);

  const doc = async (sql) => {
    try {
      return (await env.DB.prepare(sql).all()).results;
    } catch (e) {
      if (String(e).includes('no such table')) return []; // chưa có lượt nào
      throw e;
    }
  };
  try {
    const dong = await doc('SELECT ngay, phien_ban, ngon_ngu, so FROM luot_tai ORDER BY ngay DESC, phien_ban, ngon_ngu LIMIT 5000');
    const chiTiet = await doc(
      'SELECT thoi_gian, phien_ban, ngon_ngu, quoc_gia, tinh, thanh_pho, nguon FROM luot_tai_chi_tiet ORDER BY id DESC LIMIT 20000'
    );
    const xem = await doc(
      'SELECT ngay, trang, ngon_ngu, nguon, quoc_gia, may, xem, vao FROM luot_xem ORDER BY ngay DESC, xem DESC LIMIT 20000'
    );
    return tra({ ok: true, dong, chi_tiet: chiTiet, xem });
  } catch (e) {
    console.error('luot-tai', e);
    return tra({ ok: false, error: 'server' }, 500);
  }
}
