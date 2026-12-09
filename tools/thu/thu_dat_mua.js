// Bài thử hàm /api/dat-mua (B-05) không cần Cloudflare: chạy functions/api/dat-mua.js trong Edge với fetch, caches,
// D1 giả. Chạy: python tools/thu/thu_dat_mua.py  (nhúng hàm và tệp này vào một trang, in kết quả).
var KQ = [];
function in_(x) { KQ.push(x); document.getElementById('kq').textContent = KQ.join('\n'); }

// ---- Giả lập ----
var GOI_THU = [{ ma: '1nam', ten: '1 năm', ten_en: '1 year', thang: 12, so_may: 1, gia: 1200000 }];
var MC, TS, GUI, BO_NHO, DONG;   // máy chủ giả, Turnstile đạt?, các yêu cầu gửi đi, bộ nhớ đệm, bảng D1
function moi() {
  TS = true; GUI = []; BO_NHO = new Map(); DONG = [];
  MC = function (v) {
    if (v.hanh_dong === 'goi_ban') return { ok: true, mo_ban: true, goi: GOI_THU };
    return { ok: true, ma_don: 'DH261207-01', so_tien: 1200000, noi_dung: 'DH261207-01', ten_goi: '1 năm', ten_goi_en: '1 year', thang: 12, so_may: 1,
      ngan_hang: 'VCB', so_tai_khoan: '0123456789', ten_tai_khoan: 'CONG TY', qr: 'https://img.vietqr.io/image/VCB-0123456789-compact2.svg?amount=1200000', thua: 'bí mật' };
  };
}
var MAY_CHU = 'https://may-chu.thu/exec';
window.fetch = async function (url, o) {
  url = String(url);
  if (url.indexOf('challenges.cloudflare.com') >= 0) { GUI.push({ url: url }); return new Response(JSON.stringify({ success: TS })); }
  if (url === MAY_CHU) {
    var v = JSON.parse(o.body); GUI.push({ url: url, v: v });
    var r = MC(v);
    if (r instanceof Error) throw r;
    return new Response(JSON.stringify(r), { status: 200 });
  }
  throw new Error('fetch lạ ' + url);
};
// Trình duyệt có sẵn `caches`: thay bằng defineProperty (khai var không đè được).
Object.defineProperty(window, 'caches', { configurable: true, value: { default: {
  match: async function (k) { var r = BO_NHO.get(k.url); return r ? r.clone() : undefined; },
  put: async function (k, r) { BO_NHO.set(k.url, r); } } } });
var DB = {
  prepare: function (sql) {
    var tham = [];
    var st = {
      bind: function () { tham = Array.prototype.slice.call(arguments); return st; },
      run: async function () { if (/^INSERT INTO dat_mua_luot/.test(sql)) DONG.push({ ip_bam: tham[0], thoi_gian: tham[1] }); return {}; },
      first: async function () { return { n: DONG.filter(function (d) { return d.ip_bam === tham[0] && d.thoi_gian > tham[1]; }).length }; }
    };
    return st;
  }
};
function env(them) { var e = { DB: DB, TURNSTILE_SECRET: 'ts', MAY_CHU_URL: MAY_CHU, IP_SALT: 'muoi' }; for (var k in them) e[k] = them[k]; return e; }
// Yêu cầu giả (Request của trình duyệt tự bỏ đầu Origin): chỉ có url, headers.get, text() như hàm dùng.
function yeuCau(body, h) {
  var hd = { 'content-type': 'application/json', origin: 'https://tcdcad.com', 'cf-connecting-ip': '1.2.3.4' };
  for (var k in h) hd[k.toLowerCase()] = h[k];
  var chu = typeof body === 'string' ? body : JSON.stringify(body);
  return { url: 'https://tcdcad.com/api/dat-mua', method: 'POST', headers: { get: function (k) { var v = hd[k.toLowerCase()]; return v === undefined ? null : v; } },
    text: async function () { return chu; } };
}
function don(o) { var b = { goi: '1nam', email: 'Khach@Vi.Du', ten: 'Công ty A', dien_thoai: '0912', lang: 'vi', consent: true, ban_dong_y: 'dk-2026-12-02_rt-2026-12-08', website: '', token: 'tk' }; for (var k in o) b[k] = o[k]; return b; }
async function guiDon(o, e, h) { var r = await onRequestPost({ request: yeuCau(don(o), h), env: e || env() }); return { s: r.status, j: await r.json() }; }
async function layGoi(e) { var cho = []; var r = await onRequestGet({ request: new Request('https://tcdcad.com/api/dat-mua'), env: e || env(), waitUntil: function (p) { cho.push(p); } }); await Promise.all(cho); return { s: r.status, j: await r.json(), cc: r.headers.get('Cache-Control') }; }

var dat = 0, hong = 0;
async function thu(ten, f) { moi(); try { await f(); dat++; } catch (e) { hong++; in_('HỎNG ' + ten + ': ' + (e.message || e)); } }
function bang_(a, b, ghi) { if (a !== b) throw new Error((ghi || '') + ' có «' + a + '», cần «' + b + '»'); }
function dung(x, ghi) { if (!x) throw new Error(ghi || 'sai'); }

(async function () {
  await thu('GET: chưa đặt địa chỉ máy chủ thì chưa mở bán', async function () {
    var r = await layGoi(env({ MAY_CHU_URL: '' }));
    bang_(r.j.mo_ban, false); bang_(r.j.goi.length, 0); bang_(GUI.length, 0);
  });
  await thu('GET: lọc gói, nhớ 60 giây', async function () {
    GOI_THU = [{ ma: '1nam', ten: '1 năm', ten_en: '1 year', thang: 12, so_may: 1, gia: 1200000 }, { ma: 'X Y', thang: 12, so_may: 1, gia: 1 }, { ma: 'le', thang: 12, so_may: 1, gia: 1.5 }];
    var r = await layGoi();
    bang_(r.j.mo_ban, true); bang_(r.j.goi.length, 1, 'chỉ gói hợp lệ'); bang_(r.j.goi[0].gia, 1200000); bang_(r.cc, 'public, max-age=60');
    await layGoi(); bang_(GUI.length, 1, 'lần hai lấy từ bộ nhớ đệm');
  });
  await thu('GET: máy chủ báo chưa mở bán thì không hiện gói', async function () {
    MC = function () { return { ok: true, mo_ban: false, goi: GOI_THU }; };
    var r = await layGoi(); bang_(r.j.mo_ban, false); bang_(r.j.goi.length, 0);
  });
  await thu('GET: máy chủ hỏng thì 502, không nhớ', async function () {
    MC = function () { return new Error('mạng'); };
    var r = await layGoi(); bang_(r.s, 502); bang_(BO_NHO.size, 0);
  });
  await thu('POST: đơn đúng gửi máy chủ đúng dữ liệu, chỉ trả trường cho phép', async function () {
    var r = await guiDon({}, env({ KHOA_WEB: 'kw' }));
    bang_(r.s, 200); bang_(r.j.ok, true); bang_(r.j.ma_don, 'DH261207-01'); bang_(r.j.so_tien, 1200000); bang_(r.j.thua, undefined, 'trường lạ');
    dung(r.j.qr.indexOf('https://img.vietqr.io/image/') === 0, 'qr');
    var v = GUI[1].v;
    bang_(v.hanh_dong, 'dat_hang'); bang_(v.email, 'khach@vi.du'); bang_(v.goi, '1nam'); bang_(v.ten, 'Công ty A'); bang_(v.khoa_web, 'kw');
    bang_(v.ban_dong_y, 'dk-2026-12-02_rt-2026-12-08', 'B-29: gửi phiên bản đã đồng ý');
    bang_(DONG.length, 1, 'ghi lượt'); dung(DONG[0].ip_bam.length === 64 && DONG[0].ip_bam.indexOf('1.2.3.4') < 0, 'IP băm');
    r = await guiDon({}); bang_(GUI[3].v.khoa_web, undefined, 'không đặt KHOA_WEB thì không gửi');
    r = await guiDon({ ban_dong_y: '=HYPERLINK("x")' }); bang_(GUI[5].v.ban_dong_y, '', 'B-29: phiên bản sai dạng thì bỏ');
    r = await guiDon({ ban_dong_y: undefined }); bang_(GUI[7].v.ban_dong_y, '', 'B-29: trang cũ không gửi phiên bản');
  });
  await thu('POST: ảnh QR lạ bị bỏ', async function () {
    var cu = MC; MC = function (v) { var o = cu(v); o.qr = 'https://xau.vn/a.svg'; return o; };
    bang_((await guiDon({})).j.qr, '');
  });
  await thu('POST: thiếu cấu hình, sai nguồn, sai kiểu, quá lớn', async function () {
    bang_((await guiDon({}, env({ MAY_CHU_URL: '' }))).s, 503);
    bang_((await guiDon({}, env({ DB: null }))).s, 503);
    bang_((await guiDon({}, null, { Origin: 'https://xau.vn' })).s, 403);
    bang_((await guiDon({}, null, { 'Content-Type': 'text/plain' })).s, 415);
    bang_((await guiDon({}, null, { Origin: null })).s, 200, 'không có Origin (ứng dụng khác) vẫn xét tiếp');
    var r = await onRequestPost({ request: yeuCau(JSON.stringify(don({ ten: new Array(5000).join('a') }))), env: env() });
    bang_(r.status, 413);
    bang_(GUI.length, 2, 'chỉ đơn không có Origin được gửi đi');
  });
  await thu('POST: dữ liệu sai bị chặn trước khi hỏi máy chủ', async function () {
    bang_((await guiDon({ goi: '1 nam' })).j.error, 'invalid_plan');
    bang_((await guiDon({ email: 'x' })).j.error, 'invalid_email');
    bang_((await guiDon({ consent: 'true' })).j.error, 'consent_required');
    bang_((await guiDon({ token: '' })).j.error, 'turnstile_failed');
    bang_((await guiDon({ website: 'bot' })).s, 400, 'ô bẫy');
    bang_(GUI.length, 0);
  });
  await thu('POST: Turnstile hỏng thì không hỏi máy chủ, không ghi lượt', async function () {
    TS = false;
    bang_((await guiDon({})).j.error, 'turnstile_failed');
    bang_(GUI.filter(function (g) { return g.url === MAY_CHU; }).length, 0); bang_(DONG.length, 0);
  });
  await thu('POST: quá 5 lượt trong 10 phút thì 429', async function () {
    for (var i = 0; i < 5; i++) bang_((await guiDon({})).s, 200);
    var r = await guiDon({}); bang_(r.s, 429); bang_(r.j.error, 'rate_limited');
    bang_((await guiDon({}, null, { 'CF-Connecting-IP': '5.6.7.8' })).s, 200, 'IP khác vẫn đặt được');
  });
  await thu('POST: lỗi máy chủ đổi sang mã lỗi trang web', async function () {
    var bang = { chua_mo_ban: ['not_open', 409], goi_sai: ['invalid_plan', 400], email_sai: ['invalid_email', 400],
      nhieu_don_cho: ['too_many_pending', 429], qua_tai: ['busy', 429], khoa_sai: ['not_configured', 503], la: ['server_error', 502] };
    for (var k in bang) {
      MC = (function (l) { return function () { return { ok: false, loi: l, ly_do: 'x' }; }; })(k);
      var r = await guiDon({}, null, { 'CF-Connecting-IP': k });
      bang_(r.j.error, bang[k][0], k); bang_(r.s, bang[k][1], k);
    }
    MC = function () { return { loi_may_chu: true, ok: false, ly_do: 'Lỗi máy chủ' }; };
    bang_((await guiDon({}, null, { 'CF-Connecting-IP': 'z' })).j.error, 'server_error');
    MC = function () { return new Error('mạng'); };
    bang_((await guiDon({}, null, { 'CF-Connecting-IP': 'y' })).s, 502);
  });
  in_((hong ? 'KHÔNG ĐẠT' : 'ĐẠT') + ' ' + dat + ' bài' + (hong ? ', hỏng ' + hong : ''));
})();
