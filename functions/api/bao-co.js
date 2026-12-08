// Cloudflare Pages Function: POST /api/bao-co (B-06). Nhận báo có (tiền vào tài khoản công ty) từ dịch vụ SePay rồi
// chuyển cho máy chủ giấy phép: máy chủ khớp với đơn (mã đơn trong nội dung chuyển khoản), cấp mã, gửi thư cho khách.
// Không trang nào gọi hàm này; chỉ dịch vụ báo có gọi. Không ghi nội dung chuyển khoản ở đây.
// Biến môi trường (Secret, đặt trong Cloudflare, không nằm trong kho):
//   KHOA_SEPAY      khoá API đặt ở mục Webhook của SePay (kiểu xác thực «API Key»: đầu `Authorization: Apikey <khoá>`)
//   KHOA_BAO_CO     khoá chung với máy chủ (Thuộc tính KHOA_BAO_CO của máy chủ, từ 32 ký tự)
//   MAY_CHU_URL     địa chỉ máy chủ giấy phép (như /api/dat-mua)
//   TAI_KHOAN_NHAN  số tài khoản nhận tiền bán của công ty: giao dịch vào tài khoản khác (SePay nối nhiều tài khoản) thì
//                   bỏ qua, không cấp mã
// Trả lời theo SePay: 200 kèm {"success": true} là đã nhận (cả khi bỏ qua hay máy chủ giữ lại cho người xem); máy chủ
// lỗi thì 500 để SePay gửi lại (bật «Tự động gửi lại khi server trả lỗi»). Gửi lại cùng giao dịch không sao: máy chủ
// chống trùng theo mã giao dịch.

const MAX_BODY = 16384;

function json(obj, status = 200) {
  return new Response(JSON.stringify(obj), {
    status,
    headers: { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store' },
  });
}

// So hai chuỗi không lộ thời gian (không dừng sớm ở ký tự khác đầu tiên).
function bangNhau(a, b) {
  const x = new TextEncoder().encode(a), y = new TextEncoder().encode(b);
  let d = x.length ^ y.length;
  for (let i = 0; i < Math.max(x.length, y.length); i++) d |= (x[i] || 0) ^ (y[i] || 0);
  return d === 0;
}

function chu(x, dai) { return typeof x === 'string' ? x.slice(0, dai) : ''; }
function chiSo(x) { return String(x ?? '').replace(/\D/g, ''); }

// Máy chủ Apps Script trả lời bằng chuyển hướng 302 sang trang kết quả; fetch tự theo.
async function hoiMayChu(env, v) {
  const r = await fetch(env.MAY_CHU_URL, {
    method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(v), redirect: 'follow',
  });
  if (!r.ok) throw new Error('http ' + r.status);
  return r.json();
}

export async function onRequestPost({ request, env }) {
  if (!env.KHOA_SEPAY || env.KHOA_SEPAY.length < 16 || !env.KHOA_BAO_CO || !env.MAY_CHU_URL || !chiSo(env.TAI_KHOAN_NHAN)) {
    return json({ success: false, error: 'not_configured' }, 503);
  }
  const m = /^Apikey\s+(\S+)\s*$/i.exec(request.headers.get('Authorization') || '');
  if (!m || !bangNhau(m[1], env.KHOA_SEPAY)) return json({ success: false, error: 'unauthorized' }, 401);
  if (!(request.headers.get('Content-Type') || '').includes('application/json')) {
    return json({ success: false, error: 'bad_request' }, 415);
  }
  const raw = await request.text();
  if (raw.length > MAX_BODY) return json({ success: false, error: 'too_large' }, 413);
  let b;
  try { b = JSON.parse(raw); } catch (_) { return json({ success: false, error: 'bad_request' }, 400); }
  if (!b || typeof b !== 'object') return json({ success: false, error: 'bad_request' }, 400);

  // Tiền ra, hay tiền vào tài khoản khác của công ty: không phải tiền bán mã, báo đã nhận để SePay không gửi lại.
  if (b.transferType !== 'in') return json({ success: true, bo_qua: 'not_incoming' });
  if (chiSo(b.accountNumber) !== chiSo(env.TAI_KHOAN_NHAN)) {
    return json({ success: true, bo_qua: 'other_account' });
  }
  const id = String(b.id ?? '');
  const soTien = Number(b.transferAmount);
  if (!/^\d{1,20}$/.test(id) || !Number.isSafeInteger(soTien) || soTien <= 0) {
    return json({ success: false, error: 'bad_request' }, 400);
  }

  const v = {
    hanh_dong: 'tien_ve', khoa_bao_co: env.KHOA_BAO_CO, ma_gd: 'sepay:' + id, so_tien: soTien,
    noi_dung: chu(b.content, 300), mo_ta: chu(b.description, 300), ma_tham_chieu: chu(b.referenceCode, 60),
    tai_khoan: chu(String(b.accountNumber ?? ''), 30), ngay_gd: chu(b.transactionDate, 30),
  };
  let r;
  try { r = await hoiMayChu(env, v); } catch (_) { return json({ success: false, error: 'server_unavailable' }, 500); }
  if (r && r.ok === true) return json({ success: true });
  // Dữ liệu hỏng thì gửi lại cũng vậy; còn lại (chưa bật, sai khoá, lỗi bên trong máy chủ) để SePay gửi lại.
  if (r && r.loi === 'du_lieu_sai') return json({ success: false, error: 'bad_request' }, 400);
  return json({ success: false, error: 'server_error' }, 500);
}

// Mọi phương thức khác
export function onRequest() {
  return new Response(JSON.stringify({ success: false, error: 'method_not_allowed' }), {
    status: 405, headers: { 'Content-Type': 'application/json; charset=utf-8', Allow: 'POST' },
  });
}
