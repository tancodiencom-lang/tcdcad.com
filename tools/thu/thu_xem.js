// Bài thử bộ đếm lượt xem (functions/api/xem.js) không cần Cloudflare: chạy hàm trong Edge với ASSETS và D1 giả.
// Chạy: python -X utf8 tools/thu/thu_xem.py
var KQ = [];
function in_(x) { KQ.push(x); document.getElementById('kq').textContent = KQ.join('\n'); }
var GHI = [], CHO = [];
var CO = { '/': 1, '/en/': 1, '/mua': 1, '/tools/in-hang-loat': 1, '/en/mua': 1 };
var env = {
  ASSETS: { fetch: async function (u) { return new Response('', { status: CO[new URL(u).pathname] ? 200 : 404 }); } },
  DB: { prepare: function (sql) { return { run: async function () {}, bind: function () { var o = [].slice.call(arguments); return { run: async function () { GHI.push({ sql: sql, o: o }); } }; } }; } }
};
var UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/140 Safari/537.36';
// Request thật không cho đặt Origin, User-Agent: dùng vật giả đủ các phần hàm cần
async function goi(than, dau, cf) {
  GHI = []; CHO = [];
  var h = Object.assign({ 'user-agent': UA, origin: 'https://tcdcad.com' }, dau || {});
  var r = await onRequestPost({ env: env, waitUntil: function (p) { CHO.push(p); },
    request: { url: 'https://tcdcad.com/api/xem', cf: cf || { country: 'VN' }, headers: { get: function (k) { return h[k.toLowerCase()] || null; } },
      text: async function () { return typeof than === 'string' ? than : JSON.stringify(than); } } });
  await Promise.all(CHO);
  bang_(r.status, 204, 'mã trả');
  return GHI.map(function (g) { return g.o; });
}
var dat = 0, hong = 0;
function bang_(co, can, ten) { if (JSON.stringify(co) !== JSON.stringify(can)) throw new Error((ten ? ten + ': ' : '') + JSON.stringify(co) + ' ≠ ' + JSON.stringify(can)); }
async function thu(ten, f) { try { await f(); dat++; in_('đạt  ' + ten); } catch (e) { hong++; in_('HỎNG ' + ten + ': ' + e.message); } }

(async function () {
  var ngay = new Date(Date.now() + 7 * 3600 * 1000).toISOString().slice(0, 10);
  await thu('trang chủ, trang đầu của phiên: một lượt xem, một lượt truy cập', async function () {
    bang_(await goi({ t: '/', r: 'l.facebook.com', v: 1 }), [[ngay, '/', 'vi', 'l.facebook.com', 'VN', 'may_tinh', 1]]);
  });
  await thu('trang sau của phiên: chỉ thêm lượt xem', async function () {
    bang_((await goi({ t: '/mua', r: '', v: 0 }))[0].slice(1), ['/mua', 'vi', '', 'VN', 'may_tinh', 0]);
  });
  await thu('gộp /index.html, /mua.html, /en/index.html về một tên trang', async function () {
    bang_((await goi({ t: '/index.html' }))[0][1], '/'); bang_((await goi({ t: '/mua.html' }))[0][1], '/mua');
    var en = (await goi({ t: '/en/index.html' }))[0]; bang_([en[1], en[2]], ['/en/', 'en']);
  });
  await thu('điện thoại', async function () {
    bang_((await goi({ t: '/' }, { 'user-agent': 'Mozilla/5.0 (Linux; Android 15) Chrome/140 Mobile Safari/537.36' }))[0][5], 'dien_thoai');
  });
  await thu('không ghi: máy dò, nơi khác gửi, trang không có, bản xem trước, đường dẫn lạ, tin hỏng, tin dài', async function () {
    bang_(await goi({ t: '/' }, { 'user-agent': 'Googlebot/2.1' }), [], 'máy dò');
    bang_(await goi({ t: '/' }, { origin: 'https://ke-xau.example' }), [], 'nơi khác');
    bang_(await goi({ t: '/' }, { origin: '' }), [], 'không ghi nơi gửi');
    bang_(await goi({ t: '/khong-co' }), [], 'trang không có');
    bang_(await goi({ t: '/beta123456/' }), [], 'bản xem trước');
    bang_(await goi({ t: '/../mua' }), [], 'hai chấm'); bang_(await goi({ t: 'https://x.example/' }), [], 'địa chỉ đầy đủ');
    bang_(await goi('{'), [], 'tin hỏng'); bang_(await goi({ t: '/', r: 'a'.repeat(500) }), [], 'tin dài');
  });
  await thu('nguồn lạ: để trống, vẫn đếm', async function () {
    bang_((await goi({ t: '/', r: '<script>' }))[0][3], ''); bang_((await goi({ t: '/', r: '=1+1' }))[0][3], '');
  });
  await thu('chưa có D1: không lỗi', async function () { var db = env.DB; env.DB = null; try { bang_(await goi({ t: '/' }), []); } finally { env.DB = db; } });
  in_((hong ? 'HỎNG ' : 'ĐẠT ') + dat + '/' + (dat + hong));
})();
