// Cloudflare Pages Function: GET /api/luot-tai
// Trả số lượt tải tổng hợp cho bảng tính báo cáo. Bắt buộc có mật khẩu:
// biến bí mật MA_BAO_CAO (đặt trên Cloudflare, không ghi vào kho) gửi qua header Authorization: Bearer ...
// Chỉ đọc, chỉ số tổng hợp (ngày, phiên bản, ngôn ngữ, số lượt).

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

  try {
    const { results } = await env.DB.prepare(
      'SELECT ngay, phien_ban, ngon_ngu, so FROM luot_tai ORDER BY ngay DESC, phien_ban, ngon_ngu LIMIT 5000'
    ).all();
    return tra({ ok: true, dong: results });
  } catch (e) {
    if (String(e).includes('no such table')) return tra({ ok: true, dong: [] }); // chưa có lượt nào
    console.error('luot-tai', e);
    return tra({ ok: false, error: 'server' }, 500);
  }
}
