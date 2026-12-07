// Bài thử hàm /api/bao-co (B-06) không cần Cloudflare: chạy functions/api/bao-co.js trong Edge với fetch giả.
// Chạy: python -X utf8 tools/thu/thu_bao_co.py  (nhúng hàm và tệp này vào một trang, in kết quả).
var KQ = [];
function in_(x) { KQ.push(x); document.getElementById('kq').textContent = KQ.join('\n'); }

// ---- Giả lập ----
var KHOA = 'khoa-sepay-thu-0123456789', MAY_CHU = 'https://may-chu.thu/exec';
var MC, GUI;   // máy chủ giả (trả đối tượng, Error để ném, hoặc số = mã HTTP lỗi), các yêu cầu đã gửi tới máy chủ
function moi() { GUI = []; MC = function () { return { ok: true, ket_qua: 'da_cap_tu_dong' }; }; }
window.fetch = async function (url, o) {
  url = String(url);
  if (url !== MAY_CHU) throw new Error('fetch lạ ' + url);
  var v = JSON.parse(o.body); GUI.push(v);
  var r = MC(v);
  if (r instanceof Error) throw r;
  if (typeof r === 'number') return new Response('lỗi', { status: r });
  return new Response(JSON.stringify(r), { status: 200 });
};
function env(them) { var e = { KHOA_SEPAY: KHOA, KHOA_BAO_CO: 'kbc', MAY_CHU_URL: MAY_CHU, TAI_KHOAN_NHAN: '0123456789' }; for (var k in them) e[k] = them[k]; return e; }
// Thân mẫu theo tài liệu webhook SePay.
function than(o) {
  var b = { id: 92704, gateway: 'Vietcombank', transactionDate: '2026-12-15 11:08:33', accountNumber: '0123456789', code: null,
    content: 'MBVCB.123.DH261215-01.CT', transferType: 'in', transferAmount: 1200000, accumulated: 5000000, subAccount: null,
    referenceCode: 'FT26349123456', description: 'BankAPINotify MBVCB.123.DH261215-01.CT' };
  for (var k in o) b[k] = o[k];
  return b;
}
// Yêu cầu giả: chỉ có url, headers.get, text() như hàm dùng.
function yeuCau(body, h) {
  var hd = { 'content-type': 'application/json', authorization: 'Apikey ' + KHOA };
  for (var k in h) { if (h[k] === null) delete hd[k.toLowerCase()]; else hd[k.toLowerCase()] = h[k]; }
  var chu = typeof body === 'string' ? body : JSON.stringify(body);
  return { url: 'https://tcdcad.com/api/bao-co', method: 'POST', headers: { get: function (k) { var v = hd[k.toLowerCase()]; return v === undefined ? null : v; } },
    text: async function () { return chu; } };
}
async function gui(o, e, h) { var r = await onRequestPost({ request: yeuCau(typeof o === 'string' ? o : than(o), h), env: e || env() }); return { s: r.status, j: await r.json() }; }

var dat = 0, hong = 0;
async function thu(ten, f) { moi(); try { await f(); dat++; } catch (e) { hong++; in_('HỎNG ' + ten + ': ' + (e.message || e)); } }
function bang_(a, b, ghi) { if (a !== b) throw new Error((ghi || '') + ' có «' + a + '», cần «' + b + '»'); }
function dung(x, ghi) { if (!x) throw new Error(ghi || 'sai'); }

(async function () {
  await thu('Thiếu cấu hình thì 503, không gửi máy chủ', async function () {
    bang_((await gui({}, env({ KHOA_SEPAY: '' }))).s, 503);
    bang_((await gui({}, env({ KHOA_SEPAY: 'ngan' }))).s, 503, 'khoá SePay quá ngắn');
    bang_((await gui({}, env({ KHOA_BAO_CO: '' }))).s, 503);
    bang_((await gui({}, env({ MAY_CHU_URL: '' }))).s, 503);
    bang_((await gui({}, env({ TAI_KHOAN_NHAN: undefined }))).s, 503, 'thiếu tài khoản nhận');
    bang_((await gui({}, env({ TAI_KHOAN_NHAN: ' - ' }))).s, 503, 'tài khoản nhận không có số');
    bang_(GUI.length, 0);
  });
  await thu('Sai, thiếu khoá SePay thì 401, không gửi máy chủ', async function () {
    bang_((await gui({}, null, { authorization: null })).s, 401);
    bang_((await gui({}, null, { authorization: 'Apikey sai' })).s, 401);
    bang_((await gui({}, null, { authorization: 'Bearer ' + KHOA })).s, 401);
    bang_((await gui({}, null, { authorization: 'Apikey ' + KHOA + 'x' })).s, 401);
    bang_((await gui({}, null, { authorization: 'Apikey ' + KHOA.slice(0, -1) })).s, 401);
    bang_((await gui({}, null, { authorization: 'Apikey ' + KHOA + ' thua' })).s, 401);
    bang_(GUI.length, 0);
  });
  await thu('Tiền vào đúng: gửi máy chủ đủ trường, trả 200 {success: true}', async function () {
    var r = await gui({}, null, { authorization: 'apikey  ' + KHOA });
    bang_(r.s, 200); bang_(r.j.success, true); bang_(GUI.length, 1);
    var v = GUI[0];
    bang_(v.hanh_dong, 'tien_ve'); bang_(v.khoa_bao_co, 'kbc'); bang_(v.ma_gd, 'sepay:92704'); bang_(v.so_tien, 1200000);
    bang_(v.noi_dung, 'MBVCB.123.DH261215-01.CT'); bang_(v.mo_ta, 'BankAPINotify MBVCB.123.DH261215-01.CT');
    bang_(v.ma_tham_chieu, 'FT26349123456'); bang_(v.tai_khoan, '0123456789'); bang_(v.ngay_gd, '2026-12-15 11:08:33');
    bang_(JSON.stringify(r.j).indexOf('kbc'), -1, 'lộ khoá máy chủ');
  });
  await thu('Máy chủ giữ lại (giu_…) hay gửi trùng vẫn là đã nhận', async function () {
    MC = function () { return { ok: true, ket_qua: 'giu_sai_tien' }; };
    bang_((await gui({})).j.success, true);
    MC = function () { return { ok: true, trung: true, ket_qua: 'da_cap_tu_dong' }; };
    bang_((await gui({})).s, 200);
  });
  await thu('Tiền ra, tài khoản khác: 200 nhưng không gửi máy chủ', async function () {
    var r = await gui({ transferType: 'out' });
    bang_(r.s, 200); bang_(r.j.success, true); bang_(GUI.length, 0);
    bang_((await gui({ transferType: undefined })).s, 200); bang_(GUI.length, 0);
    r = await gui({ accountNumber: '9999999999' }, env({ TAI_KHOAN_NHAN: '0123 456 789' }));
    bang_(r.s, 200); bang_(GUI.length, 0);
    r = await gui({ accountNumber: null });
    bang_(r.s, 200); bang_(GUI.length, 0, 'không có số tài khoản thì bỏ qua');
    r = await gui({}, env({ TAI_KHOAN_NHAN: '0123 456 789' }));
    bang_(r.s, 200); bang_(GUI.length, 1, 'đúng tài khoản (khác dấu cách) thì gửi');
  });
  await thu('Dữ liệu sai: 400/413/415, không gửi máy chủ', async function () {
    bang_((await gui('{hỏng')).s, 400);
    bang_((await gui('null')).s, 400);
    bang_((await gui({ id: 'abc' })).s, 400);
    bang_((await gui({ id: undefined })).s, 400);
    bang_((await gui({ transferAmount: 0 })).s, 400);
    bang_((await gui({ transferAmount: -5 })).s, 400);
    bang_((await gui({ transferAmount: 1.5 })).s, 400);
    bang_((await gui({ transferAmount: '1200000' })).s, 200, 'số dạng chữ vẫn nhận');
    bang_((await gui({ content: new Array(20000).join('x') })).s, 413);
    bang_((await gui({}, null, { 'content-type': 'application/x-www-form-urlencoded' })).s, 415);
    bang_(GUI.length, 1);
  });
  await thu('Nội dung dài bị cắt; trường không phải chữ thành rỗng', async function () {
    await gui({ content: new Array(500).join('a'), description: { x: 1 }, referenceCode: 123 });
    bang_(GUI[0].noi_dung.length, 300); bang_(GUI[0].mo_ta, ''); bang_(GUI[0].ma_tham_chieu, '');
  });
  await thu('Máy chủ lỗi: 500 để SePay gửi lại; dữ liệu máy chủ chê: 400', async function () {
    MC = function () { return new Error('mạng'); };
    bang_((await gui({})).s, 500);
    MC = function () { return 502; };
    bang_((await gui({})).s, 500);
    MC = function () { return { ok: false, loi: 'khoa_sai' }; };
    bang_((await gui({})).s, 500);
    MC = function () { return { ok: false, loi: 'chua_bat' }; };
    bang_((await gui({})).s, 500);
    MC = function () { return { ok: false, loi_may_chu: true, ly_do: 'Lỗi máy chủ: x' }; };
    var r = await gui({});
    bang_(r.s, 500); bang_(r.j.success, false); bang_(JSON.stringify(r.j).indexOf('Lỗi máy chủ'), -1, 'lộ lỗi bên trong');
    MC = function () { return { ok: false, loi: 'du_lieu_sai' }; };
    bang_((await gui({})).s, 400);
  });
  await thu('Phương thức khác: 405', async function () {
    var r = onRequest();
    bang_(r.status, 405); bang_(r.headers.get('Allow'), 'POST');
  });
  await thu('So khoá: bangNhau', async function () {
    dung(bangNhau('abc', 'abc')); dung(!bangNhau('abc', 'abd')); dung(!bangNhau('abc', 'abcd')); dung(!bangNhau('', 'a'));
    dung(bangNhau('khoá', 'khoá'));
  });
  in_((hong ? 'KHÔNG ĐẠT' : 'ĐẠT') + ' ' + dat + ' bài' + (hong ? ', hỏng ' + hong : ''));
})();
