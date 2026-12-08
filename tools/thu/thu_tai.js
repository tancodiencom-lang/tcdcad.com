// Bài thử nút tải /tai (functions/tai.js) không cần Cloudflare: chạy hàm trong Edge với ASSETS giả trả version.json.
// Chạy: python tools/thu/thu_tai.py  (nhúng hàm và tệp này vào một trang, in kết quả).
var KQ = [];
function in_(x) { KQ.push(x); document.getElementById('kq').textContent = KQ.join('\n'); }

var VJ = null;  // version.json mà ASSETS giả trả; Error thì ASSETS lỗi
var env = { ASSETS: { fetch: async function () {
  if (VJ instanceof Error) throw VJ;
  return new Response(typeof VJ === 'string' ? VJ : JSON.stringify(VJ));
} } };  // không có DB: không đếm lượt tải

async function goi(vj, method) {
  VJ = vj;
  var r = await onRequest({ request: new Request('https://tcdcad.com/tai?l=vi', { method: method || 'GET' }), env: env,
    waitUntil: function () {} });
  return { s: r.status, den: r.headers.get('Location'), dem: r.headers.get('Cache-Control') };
}

var dat = 0, hong = 0;
function bang_(co, can, ten) { if (co !== can) throw new Error((ten ? ten + ': ' : '') + JSON.stringify(co) + ' ≠ ' + JSON.stringify(can)); }
async function thu(ten, f) {
  try { await f(); dat++; in_('đạt  ' + ten); } catch (e) { hong++; in_('HỎNG ' + ten + ': ' + e.message); }
}

(async function () {
  var DL = 'https://dl.tcdcad.com/';
  await thu('không có file: tới bộ cài .exe đúng số bản (như trước R-27)', async function () {
    var r = await goi({ version: '1.0.3', sha256: 'x' });
    bang_(r.s, 302); bang_(r.den, DL + 'TCD_CAD_Setup_1.0.3.exe'); bang_(r.dem, 'no-store');
  });
  await thu('file là tệp zip đúng số bản: tới tệp zip', async function () {
    bang_((await goi({ version: '1.0.3', file: 'TCD_CAD_Setup_1.0.3.zip' })).den, DL + 'TCD_CAD_Setup_1.0.3.zip');
    bang_((await goi({ version: '1.0.4', file: 'TCD_CAD_Setup_1.0.4.exe' })).den, DL + 'TCD_CAD_Setup_1.0.4.exe');
  });
  await thu('file lạ hay khác số bản: bỏ qua, tới bộ cài .exe đúng số bản', async function () {
    var la = ['TCD_CAD_Setup_1.0.2.zip', 'https://ke-xau.example/TCD_CAD_Setup_1.0.3.zip', '../TCD_CAD_Setup_1.0.3.zip',
      'TCD_CAD_Setup_1.0.3.zip?x=1', 'TCD_CAD_Setup_Latest.zip', 'TCD_CAD_1.0.3.zip', 7];
    for (var i = 0; i < la.length; i++) bang_((await goi({ version: '1.0.3', file: la[i] })).den, DL + 'TCD_CAD_Setup_1.0.3.exe', String(la[i]));
  });
  await thu('version.json hỏng hay không đọc được: tới bộ cài mới nhất', async function () {
    bang_((await goi({ version: 'x', file: 'TCD_CAD_Setup_x.zip' })).den, DL + 'TCD_CAD_Setup_Latest.exe');
    bang_((await goi('không phải json')).den, DL + 'TCD_CAD_Setup_Latest.exe');
    bang_((await goi(new Error('ASSETS lỗi'))).den, DL + 'TCD_CAD_Setup_Latest.exe');
  });
  await thu('chỉ nhận GET, HEAD', async function () {
    bang_((await goi({ version: '1.0.3' }, 'HEAD')).s, 302);
    var r = await goi({ version: '1.0.3' }, 'POST');
    bang_(r.s, 405); bang_(r.den, null);
  });
  in_((hong ? 'KHÔNG ĐẠT' : 'ĐẠT') + ' ' + dat + ' bài' + (hong ? ', hỏng ' + hong : ''));
})();
