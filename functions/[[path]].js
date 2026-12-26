// Cloudflare Pages Function: trang xem trước kín (T-20).
// Chỉ mở khi đoạn đầu của địa chỉ đúng mã xem; kho này chỉ giữ dấu băm của mã, không giữ mã, không giữ nội dung.
// Sai mã thì trả lời như trang không có. Nội dung lấy từ kho tệp của công ty, thư mục suy từ mã.
// _routes.json chỉ cho địa chỉ bắt đầu bằng /beta đi qua hàm này; các trang khác của website không chạy qua đây.
// Phải đặt ở functions/[[path]].js: Cloudflare xếp đường dài trước, để trong functions/[ma]/ thì hàm này giành mất /tai (đã thấy khi thử 26/12/2026).
// Phần /api/ của trang xem trước: góp ý, tài khoản, đơn thử. Bảng D1 mang tiền tố xt_, tách khỏi bảng đang dùng.
// Biến môi trường: DB (D1), IP_SALT hoặc TURNSTILE_SECRET (muối băm địa chỉ mạng, ký link tải), MAY_CHU_URL và KHOA_WEB (như dat-mua.js),
// KHO_BO_CAI (Secret: tên thư mục ngẫu nhiên để bộ cài bản đầy đủ trong kho tệp; chưa đặt thì chưa có gì để tải).

const BAM_MA = '4b715ee16d820d5ce0f56b7f2d7e8386d1b10dd770b0ce5b2e9dd1b7f3446018';
const KHO = 'https://dl.tcdcad.com/xem-truoc/';
const MA_RE = /^beta[0-9a-z-]{12,40}$/;
const EMAIL_RE = /^[^\s@]{1,64}@[^\s@.]+(\.[^\s@.]+)+$/;
const KHOA_RE = /^[0-9a-f]{64}$/;
const NGAY = 86400000;
const PHIEN_NGAY = 30;
const PHUT_GIOI_HAN = 10;
const GIO_TAI = 1; // link tải bộ cài bản đầy đủ sống ngần ấy giờ

const LOAI_TEP = {
  html: 'text/html; charset=utf-8', css: 'text/css; charset=utf-8', js: 'text/javascript; charset=utf-8',
  json: 'application/json; charset=utf-8', svg: 'image/svg+xml', webp: 'image/webp', png: 'image/png', jpg: 'image/jpeg',
  mp4: 'video/mp4', woff2: 'font/woff2', ico: 'image/x-icon', pdf: 'application/pdf',
};

// no-referrer: bấm sang trang khác không để lộ địa chỉ kín.
const CHUNG = {
  'X-Robots-Tag': 'noindex, nofollow, noarchive, nosnippet',
  'Referrer-Policy': 'no-referrer',
  'X-Content-Type-Options': 'nosniff',
  'X-Frame-Options': 'DENY',
  'Permissions-Policy': 'camera=(), microphone=(), geolocation=(), payment=()',
  'Content-Security-Policy': "default-src 'none'; script-src 'self'; style-src 'self' https://fonts.googleapis.com; "
    + "font-src 'self' https://fonts.gstatic.com; img-src 'self' data:; media-src 'self'; connect-src 'self'; form-action 'self'; "
    + "base-uri 'self'; frame-ancestors 'none'; upgrade-insecure-requests",
};

const hex = (b) => [...new Uint8Array(b)].map((x) => x.toString(16).padStart(2, '0')).join('');
const bam = async (s) => hex(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s)));
const ngauNhien = (n) => hex(crypto.getRandomValues(new Uint8Array(n)));
const chu = (x, dai) => (typeof x === 'string' ? x.trim().slice(0, dai) : '');
const luc = (ms = 0) => new Date(Date.now() + ms).toISOString();

function bangNhau(a, b) {
  if (a.length !== b.length) return false;
  let khac = 0;
  for (let i = 0; i < a.length; i++) khac |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return khac === 0;
}

// Chữ dễ đọc: bỏ I, O, 0, 1.
function maChu(n) {
  const bang = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
  return [...crypto.getRandomValues(new Uint8Array(n))].map((x) => bang[x % 32]).join('');
}

function tra(obj, status = 200, them = {}) {
  return new Response(JSON.stringify(obj), {
    status, headers: { ...CHUNG, 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store', ...them },
  });
}
const loi = (ma, status = 400) => tra({ ok: false, loi: ma }, status);

const BANG = [
  'CREATE TABLE IF NOT EXISTS xt_nguoi (id INTEGER PRIMARY KEY AUTOINCREMENT, email TEXT NOT NULL UNIQUE, muoi TEXT NOT NULL, khoa TEXT NOT NULL, ten TEXT NOT NULL DEFAULT \'\', dien_thoai TEXT NOT NULL DEFAULT \'\', cong_ty TEXT NOT NULL DEFAULT \'\', mst TEXT NOT NULL DEFAULT \'\', dia_chi TEXT NOT NULL DEFAULT \'\', nhan_tin INTEGER NOT NULL DEFAULT 0, ma_gt TEXT NOT NULL, nguoi_gt INTEGER, luc TEXT NOT NULL)',
  'CREATE TABLE IF NOT EXISTS xt_phien (bam TEXT PRIMARY KEY, nguoi INTEGER NOT NULL, het TEXT NOT NULL)',
  'CREATE TABLE IF NOT EXISTS xt_don (ma TEXT PRIMARY KEY, nguoi INTEGER NOT NULL, goi TEXT NOT NULL, ten_goi TEXT NOT NULL, so_may INTEGER NOT NULL, thang INTEGER NOT NULL, tien INTEGER NOT NULL, gia_han TEXT NOT NULL DEFAULT \'\', hoa_don TEXT NOT NULL DEFAULT \'\', trang_thai TEXT NOT NULL, luc TEXT NOT NULL)',
  'CREATE TABLE IF NOT EXISTS xt_ma (ma TEXT PRIMARY KEY, nguoi INTEGER NOT NULL, ten_goi TEXT NOT NULL, so_may INTEGER NOT NULL, het TEXT NOT NULL, thu INTEGER NOT NULL DEFAULT 0, may TEXT NOT NULL DEFAULT \'[]\', luc TEXT NOT NULL)',
  'CREATE TABLE IF NOT EXISTS xt_gop_y (id INTEGER PRIMARY KEY AUTOINCREMENT, trang TEXT NOT NULL, muc TEXT NOT NULL, trich TEXT NOT NULL, noi_dung TEXT NOT NULL, xong INTEGER NOT NULL DEFAULT 0, tra_loi TEXT NOT NULL DEFAULT \'\', luc TEXT NOT NULL)',
  'CREATE TABLE IF NOT EXISTS xt_luot (khoa TEXT NOT NULL, luc TEXT NOT NULL)',
  'CREATE INDEX IF NOT EXISTS xt_luot_i ON xt_luot (khoa, luc)',
];
let coBang = false;
async function taoBang(db) {
  if (coBang) return;
  for (const s of BANG) await db.prepare(s).run();
  coBang = true;
}

// Giới hạn lượt theo khoá (địa chỉ mạng đã băm, email đã băm). Trả true khi quá.
async function quaLuot(db, khoa, toiDa) {
  const r = await db.prepare('SELECT COUNT(*) AS n FROM xt_luot WHERE khoa = ? AND luc > ?').bind(khoa, luc(-PHUT_GIOI_HAN * 60000)).first();
  return !!r && r.n >= toiDa;
}
async function ghiLuot(db, khoa) {
  await db.prepare('INSERT INTO xt_luot (khoa, luc) VALUES (?, ?)').bind(khoa, luc()).run();
  await db.prepare('DELETE FROM xt_luot WHERE luc < ?').bind(luc(-NGAY)).run();
}

const bamKhoa = (muoi, khoa) => bam(`${muoi}:${khoa}`);

function layPhien(request) {
  const m = /(?:^|;\s*)tcd_xt=([0-9a-f]{64})(?:;|$)/.exec(request.headers.get('Cookie') || '');
  return m ? m[1] : '';
}
const banh = (goc, gt, giay) => `tcd_xt=${gt}; Path=${goc}; Max-Age=${giay}; HttpOnly; Secure; SameSite=Lax`;

async function nguoiDung(db, request) {
  const p = layPhien(request);
  if (!p) return null;
  return db.prepare('SELECT n.* FROM xt_phien p JOIN xt_nguoi n ON n.id = p.nguoi WHERE p.bam = ? AND p.het > ?').bind(await bam(p), luc()).first();
}
async function moPhien(db, goc, id) {
  const p = ngauNhien(32);
  await db.prepare('DELETE FROM xt_phien WHERE het < ?').bind(luc()).run();
  await db.prepare('INSERT INTO xt_phien (bam, nguoi, het) VALUES (?, ?, ?)').bind(await bam(p), id, luc(PHIEN_NGAY * NGAY)).run();
  return { 'Set-Cookie': banh(goc, p, PHIEN_NGAY * 86400) };
}

function congThang(tu, thang) {
  const d = new Date(tu), ngay = d.getUTCDate();
  d.setUTCMonth(d.getUTCMonth() + thang);
  if (d.getUTCDate() !== ngay) d.setUTCDate(0);
  return d.toISOString();
}

const hoSo = (n) => ({ email: n.email, ten: n.ten, dien_thoai: n.dien_thoai, cong_ty: n.cong_ty, mst: n.mst, dia_chi: n.dia_chi, nhan_tin: !!n.nhan_tin, ma_gt: n.ma_gt, luc: n.luc });

async function toanBo(db, n) {
  const don = (await db.prepare('SELECT ma, goi, ten_goi, so_may, thang, tien, gia_han, trang_thai, luc FROM xt_don WHERE nguoi = ? ORDER BY luc DESC LIMIT 50').bind(n.id).all()).results;
  const ma = (await db.prepare('SELECT ma, ten_goi, so_may, het, thu, may, luc FROM xt_ma WHERE nguoi = ? ORDER BY luc DESC LIMIT 50').bind(n.id).all()).results;
  const gt = await db.prepare('SELECT COUNT(DISTINCT n.id) AS nguoi, COALESCE(SUM(d.tien), 0) AS tien FROM xt_nguoi n LEFT JOIN xt_don d ON d.nguoi = n.id AND d.trang_thai = \'da_tra\' WHERE n.nguoi_gt = ?').bind(n.id).first();
  return { ok: true, nguoi: hoSo(n), don, ma: ma.map((m) => ({ ...m, thu: !!m.thu, may: JSON.parse(m.may) })), gioi_thieu: gt };
}

async function goiBan(kho) {
  const r = await fetch(`${kho}goi.json`);
  if (!r.ok) throw new Error('goi.json ' + r.status);
  return r.json();
}

// B-14: link tải bộ cài bản đầy đủ có hạn và chữ ký. Kho tệp mở công khai nên tên thư mục là bí mật: chỉ nằm trong biến
// KHO_BO_CAI, không suy ra được từ địa chỉ trang hay từ mã nguồn này, không trả cho người tải.
const kyTai = (muoi, het) => bam(`${muoi}:bo-cai:${het}`);
const LOI_MA = { ma_sai: 'ma_kich_hoat_sai', ma_khoa: 'ma_khoa', het_han: 'het_han', khong_du_quyen: 'khong_du_quyen' };

async function boCaiDangCo(env) { // bo-cai.json: { tep, ban, mb, sha256 }
  if (!env.KHO_BO_CAI) return null;
  if (!/^[0-9a-f]{40}$/.test(env.KHO_BO_CAI)) throw new Error('KHO_BO_CAI sai dạng');
  const r = await fetch(`${KHO}${env.KHO_BO_CAI}/bo-cai.json`);
  if (!r.ok) throw new Error('bo-cai.json ' + r.status);
  const g = await r.json();
  if (!/^[A-Za-z0-9_.-]+$/.test(g.tep)) throw new Error('bo-cai.json sai tên tệp');
  return g;
}

async function boCai({ request, env }, goc, url) {
  const muoi = env.IP_SALT || env.TURNSTILE_SECRET, h = url.searchParams.get('h') || '', k = url.searchParams.get('k') || '';
  if (request.method !== 'GET' && request.method !== 'HEAD') return new Response(null, { status: 405, headers: { ...CHUNG, Allow: 'GET, HEAD' } });
  const ve = (vi) => new Response(null, { status: 302, headers: { ...CHUNG, 'Cache-Control': 'no-store', Location: `${goc}tai-day-du?${vi}=1` } });
  if (!muoi || !/^\d{13}$/.test(h) || Number(h) < Date.now() || !bangNhau(await kyTai(muoi, h), k)) return ve('het');
  const g = await boCaiDangCo(env).catch(() => null);
  if (!g) return ve('loi');
  const doan = request.headers.get('Range'), r = await fetch(`${KHO}${env.KHO_BO_CAI}/${g.tep}`, { headers: doan ? { Range: doan } : {} });
  if (!r.ok) return ve('loi');
  const d = { ...CHUNG, 'Content-Type': 'application/octet-stream', 'Content-Disposition': `attachment; filename="${g.tep}"`, 'Cache-Control': 'private, no-store' };
  for (const x of ['Content-Length', 'Content-Range', 'Accept-Ranges']) { const y = r.headers.get(x); if (y) d[x] = y; }
  return new Response(request.method === 'HEAD' ? null : r.body, { status: r.status, headers: d });
}

async function api(ctx, goc, kho, viec) {
  const { request, env } = ctx, db = env.DB;
  if (!db) return loi('chua_noi_du_lieu', 503);
  await taoBang(db);
  const doc = request.method === 'GET';
  if (!doc && request.method !== 'POST') return loi('sai_cach_goi', 405);

  if (doc) {
    if (viec === 'gop-y') return tra({ ok: true, ds: (await db.prepare('SELECT id, trang, muc, trich, noi_dung, xong, tra_loi, luc FROM xt_gop_y WHERE xong >= 0 ORDER BY id DESC LIMIT 500').all()).results });
    if (viec === 'toi') { const n = await nguoiDung(db, request); return n ? tra(await toanBo(db, n)) : loi('chua_dang_nhap', 401); }
    if (viec === 'kiem') { // tự kiểm: ghi, đọc, xoá một dòng tạm
      const k = 'kiem:' + ngauNhien(8), t = Date.now();
      await db.prepare('INSERT INTO xt_luot (khoa, luc) VALUES (?, ?)').bind(k, luc()).run();
      const r = await db.prepare('SELECT COUNT(*) AS n FROM xt_luot WHERE khoa = ?').bind(k).first();
      await db.prepare('DELETE FROM xt_luot WHERE khoa = ?').bind(k).run();
      return tra({ ok: r.n === 1, ms: Date.now() - t });
    }
    return loi('khong_co', 404);
  }

  // Chỉ nhận từ chính trang này
  const nguon = request.headers.get('Origin');
  if (nguon) {
    let cung = false;
    try { cung = new URL(nguon).host === new URL(request.url).host; } catch (_) { /* không hợp lệ */ }
    if (!cung) return loi('khac_nguon', 403);
  }
  if (!(request.headers.get('Content-Type') || '').includes('application/json')) return loi('sai_dang', 415);
  const tho = await request.text();
  if (tho.length > 12000) return loi('qua_dai', 413);
  let v;
  try { v = JSON.parse(tho); } catch (_) { return loi('sai_dang'); }
  if (!v || typeof v !== 'object') return loi('sai_dang');

  const muoiIp = env.IP_SALT || env.TURNSTILE_SECRET;
  if (!muoiIp) return loi('chua_noi_du_lieu', 503);
  const ip = 'ip:' + (await bam(`${muoiIp}:${request.headers.get('CF-Connecting-IP') || ''}`)).slice(0, 32);

  if (viec === 'gop-y') {
    const nd = chu(v.noi_dung, 4000);
    if (!nd) return loi('trong');
    if (await quaLuot(db, ip + ':gy', 120)) return loi('qua_nhieu', 429);
    await ghiLuot(db, ip + ':gy');
    await db.prepare('INSERT INTO xt_gop_y (trang, muc, trich, noi_dung, luc) VALUES (?, ?, ?, ?, ?)')
      .bind(chu(v.trang, 80), chu(v.muc, 120), chu(v.trich, 300), nd, luc()).run();
    return tra({ ok: true });
  }
  if (viec === 'gop-y/sua') {
    const id = Number(v.id);
    if (!Number.isSafeInteger(id)) return loi('sai_dang');
    if (v.xoa === true) await db.prepare('UPDATE xt_gop_y SET xong = -1 WHERE id = ?') /* ẩn, không xoá hẳn */.bind(id).run();
    else await db.prepare('UPDATE xt_gop_y SET xong = ?, tra_loi = ? WHERE id = ?').bind(v.xong ? 1 : 0, chu(v.tra_loi, 1000), id).run();
    return tra({ ok: true });
  }

  if (viec === 'tai-day-du') { // mã mẫu của bản xem trước xem trong xt_ma; mã thật hỏi máy chủ giấy phép
    if (await quaLuot(db, ip + ':td', 10)) return loi('qua_nhieu', 429);
    await ghiLuot(db, ip + ':td');
    const m = chu(v.ma, 40).toUpperCase();
    if (!/^TCD(-[A-Z0-9]{3,4}){4}$/.test(m)) return loi('ma_kich_hoat_sai');
    if (m.startsWith('TCD-MAU-')) {
      const d = await db.prepare('SELECT het FROM xt_ma WHERE ma = ?').bind(m).first();
      if (!d) return loi('ma_kich_hoat_sai');
      return d.het <= luc() ? loi('het_han') : loi('chua_co_tep', 409); // mã mẫu ai có link cũng lấy được: không đưa tệp
    }
    if (!env.MAY_CHU_URL || !env.KHOA_WEB) return loi('chua_mo', 503);
    const r = await fetch(env.MAY_CHU_URL, { method: 'POST', headers: { 'Content-Type': 'application/json' }, redirect: 'follow',
      body: JSON.stringify({ hanh_dong: 'tai_day_du', ma: m, khoa_web: env.KHOA_WEB }) });
    const kq = r.ok ? await r.json() : {};
    if (kq.ok !== true) return LOI_MA[kq.loi] ? loi(LOI_MA[kq.loi]) : loi('may_chu', 502);
    const g = await boCaiDangCo(env);
    if (!g) return loi('chua_co_tep', 409);
    const het = String(Date.now() + GIO_TAI * 3600000);
    return tra({ ok: true, link: `bo-cai?h=${het}&k=${await kyTai(muoiIp, het)}`, ban: g.ban, mb: g.mb, sha256: g.sha256 });
  }

  if (viec === 'dang-ky' || viec === 'dang-nhap') {
    const email = chu(v.email, 254).toLowerCase(), khoa = chu(v.khoa, 64);
    if (!EMAIL_RE.test(email)) return loi('email_sai');
    if (!KHOA_RE.test(khoa)) return loi('mat_khau_sai');
    const theoEmail = 'em:' + (await bam(email)).slice(0, 32);
    if (await quaLuot(db, ip, 20) || await quaLuot(db, theoEmail, 10)) return loi('qua_nhieu', 429);
    const cu = await db.prepare('SELECT * FROM xt_nguoi WHERE email = ?').bind(email).first();
    if (viec === 'dang-nhap') {
      const dung = bangNhau(await bamKhoa(cu ? cu.muoi : 'x', khoa), cu ? cu.khoa : '0'.repeat(64));
      if (!dung) { await ghiLuot(db, ip); await ghiLuot(db, theoEmail); return loi('sai_dang_nhap', 401); }
      return tra({ ok: true }, 200, await moPhien(db, goc, cu.id));
    }
    if (v.dong_y !== true) return loi('chua_dong_y');
    await ghiLuot(db, ip);
    if (cu) return loi('da_co', 409);
    const gt = chu(v.ma_gt, 12).toUpperCase();
    const ai = gt ? await db.prepare('SELECT id FROM xt_nguoi WHERE ma_gt = ?').bind(gt).first() : null;
    if (gt && !ai) return loi('ma_gt_sai');
    const muoi = ngauNhien(16);
    await db.prepare('INSERT INTO xt_nguoi (email, muoi, khoa, ten, nhan_tin, ma_gt, nguoi_gt, luc) VALUES (?, ?, ?, ?, ?, ?, ?, ?)')
      .bind(email, muoi, await bamKhoa(muoi, khoa), chu(v.ten, 100), v.nhan_tin === true ? 1 : 0, maChu(8), ai ? ai.id : null, luc()).run();
    const moi = await db.prepare('SELECT id FROM xt_nguoi WHERE email = ?').bind(email).first();
    return tra({ ok: true }, 200, await moPhien(db, goc, moi.id));
  }
  if (viec === 'dang-xuat') {
    const p = layPhien(request);
    if (p) await db.prepare('DELETE FROM xt_phien WHERE bam = ?').bind(await bam(p)).run();
    return tra({ ok: true }, 200, { 'Set-Cookie': banh(goc, '', 0) });
  }

  const n = await nguoiDung(db, request);
  if (!n) return loi('chua_dang_nhap', 401);

  if (viec === 'ho-so') {
    await db.prepare('UPDATE xt_nguoi SET ten = ?, dien_thoai = ?, cong_ty = ?, mst = ?, dia_chi = ?, nhan_tin = ? WHERE id = ?')
      .bind(chu(v.ten, 100), chu(v.dien_thoai, 30), chu(v.cong_ty, 200), chu(v.mst, 20), chu(v.dia_chi, 300), v.nhan_tin === true ? 1 : 0, n.id).run();
    return tra({ ok: true });
  }
  if (viec === 'doi-mat-khau') {
    if (typeof v.khoa !== 'string' || !KHOA_RE.test(v.khoa) || typeof v.khoa_moi !== 'string' || !KHOA_RE.test(v.khoa_moi)) return loi('mat_khau_sai');
    if (await quaLuot(db, 'mk:' + n.id, 8)) return loi('qua_nhieu', 429);
    if (!bangNhau(await bamKhoa(n.muoi, v.khoa), n.khoa)) { await ghiLuot(db, 'mk:' + n.id); return loi('mat_khau_cu_sai', 401); }
    const muoi = ngauNhien(16);
    await db.prepare('UPDATE xt_nguoi SET muoi = ?, khoa = ? WHERE id = ?').bind(muoi, await bamKhoa(muoi, v.khoa_moi), n.id).run();
    await db.prepare('DELETE FROM xt_phien WHERE nguoi = ? AND bam <> ?').bind(n.id, await bam(layPhien(request))).run();
    return tra({ ok: true });
  }
  if (viec === 'xoa-tai-khoan') {
    if (await quaLuot(db, 'mk:' + n.id, 8)) return loi('qua_nhieu', 429);
    if (!bangNhau(await bamKhoa(n.muoi, chu(v.khoa, 64)), n.khoa)) { await ghiLuot(db, 'mk:' + n.id); return loi('mat_khau_cu_sai', 401); }
    for (const b of ['xt_phien', 'xt_don', 'xt_ma']) await db.prepare(`DELETE FROM ${b} WHERE nguoi = ?`).bind(n.id).run();
    await db.prepare('DELETE FROM xt_nguoi WHERE id = ?').bind(n.id).run();
    return tra({ ok: true }, 200, { 'Set-Cookie': banh(goc, '', 0) });
  }

  // Dùng thử, đặt mua: mã phát ra ở đây là mã mẫu, không kích hoạt được phần mềm.
  const themMa = (ten, soMay, het, thu) => {
    const ma = `TCD-MAU-${maChu(4)}-${maChu(4)}-${maChu(4)}`;
    return db.prepare('INSERT INTO xt_ma (ma, nguoi, ten_goi, so_may, het, thu, luc) VALUES (?, ?, ?, ?, ?, ?, ?)').bind(ma, n.id, ten, soMay, het, thu, luc()).run().then(() => ma);
  };
  if (viec === 'dung-thu') {
    const g = await goiBan(kho);
    if (await db.prepare('SELECT ma FROM xt_ma WHERE nguoi = ? AND thu = 1').bind(n.id).first()) return loi('da_dung_thu', 409);
    return tra({ ok: true, ma: await themMa(g.thu.ten, 1, luc(g.thu.ngay * NGAY), 1) });
  }
  if (viec === 'don') {
    const g = await goiBan(kho), goi = g.goi.find((x) => x.ma === v.goi), soMay = Number(v.so_may);
    if (!goi) return loi('goi_sai');
    if (!Number.isSafeInteger(soMay) || soMay < 1 || soMay > 200) return loi('so_may_sai');
    if (v.dong_y !== true) return loi('chua_dong_y');
    let giaHan = chu(v.gia_han, 40), may = soMay;
    if (giaHan) {
      const m = await db.prepare('SELECT so_may, thu FROM xt_ma WHERE ma = ? AND nguoi = ?').bind(giaHan, n.id).first();
      if (!m || m.thu) return loi('ma_sai');
      may = m.so_may;
    }
    const cho = await db.prepare('SELECT COUNT(*) AS n FROM xt_don WHERE nguoi = ? AND trang_thai = \'cho_tien\'').bind(n.id).first();
    if (cho.n >= 5) return loi('nhieu_don_cho', 429);
    const tien = Math.round(goi.gia * may * (may >= g.giam.tu_may ? 1 - g.giam.phan_tram / 100 : 1));
    const h = v.hoa_don && typeof v.hoa_don === 'object' ? { ten: chu(v.hoa_don.ten, 200), mst: chu(v.hoa_don.mst, 20), dia_chi: chu(v.hoa_don.dia_chi, 300), email: chu(v.hoa_don.email, 254) } : null;
    const ma = `DH${luc(7 * 3600000).slice(2, 10).replace(/-/g, '')}-${maChu(4)}`;
    await db.prepare('INSERT INTO xt_don (ma, nguoi, goi, ten_goi, so_may, thang, tien, gia_han, hoa_don, trang_thai, luc) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, \'cho_tien\', ?)')
      .bind(ma, n.id, goi.ma, goi.ten, may, goi.thang, tien, giaHan, h ? JSON.stringify(h) : '', luc()).run();
    return tra({ ok: true, ma });
  }
  if (viec === 'don/da-chuyen' || viec === 'don/huy') { // xem trước: người xem tự bấm «đã nhận tiền» thay cho báo có của ngân hàng
    const d = await db.prepare('SELECT * FROM xt_don WHERE ma = ? AND nguoi = ?').bind(chu(v.ma, 40), n.id).first();
    if (!d || d.trang_thai !== 'cho_tien') return loi('don_sai', 404);
    if (viec === 'don/huy') { await db.prepare('UPDATE xt_don SET trang_thai = \'huy\' WHERE ma = ?').bind(d.ma).run(); return tra({ ok: true }); }
    const doi = await db.prepare('UPDATE xt_don SET trang_thai = \'da_tra\' WHERE ma = ? AND trang_thai = \'cho_tien\'').bind(d.ma).run();
    if (doi.meta.changes !== 1) return loi('don_sai', 404); // hai yêu cầu cùng lúc: chỉ một được giao mã
    if (d.gia_han) {
      const m = await db.prepare('SELECT het FROM xt_ma WHERE ma = ? AND nguoi = ?').bind(d.gia_han, n.id).first();
      const tu = m.het > luc() ? m.het : luc();
      await db.prepare('UPDATE xt_ma SET het = ?, ten_goi = ? WHERE ma = ?').bind(congThang(tu, d.thang), d.ten_goi, d.gia_han).run();
      return tra({ ok: true, ma: d.gia_han });
    }
    return tra({ ok: true, ma: await themMa(d.ten_goi, d.so_may, congThang(luc(), d.thang), 0) });
  }
  if (viec === 'may/them' || viec === 'may/go') {
    const m = await db.prepare('SELECT * FROM xt_ma WHERE ma = ? AND nguoi = ?').bind(chu(v.ma, 40), n.id).first();
    if (!m) return loi('ma_sai', 404);
    let may = JSON.parse(m.may);
    if (viec === 'may/them') {
      if (may.length >= m.so_may) return loi('het_cho', 409);
      may.push({ id: ngauNhien(4), ten: `MAY-MAU-${may.length + 1}`, luc: luc() });
    } else may = may.filter((x) => x.id !== v.id);
    await db.prepare('UPDATE xt_ma SET may = ? WHERE ma = ?').bind(JSON.stringify(may), m.ma).run();
    return tra({ ok: true });
  }
  return loi('khong_co', 404);
}

async function tep(request, kho, duong, ban) {
  if (request.method !== 'GET' && request.method !== 'HEAD') return new Response(null, { status: 405, headers: { ...CHUNG, Allow: 'GET, HEAD' } });
  let p = duong || 'index.html';
  if (p.endsWith('/')) p += 'index.html';
  if (!/\.[a-z0-9]{2,5}$/.test(p)) p += '.html';
  if (p.includes('..') || !/^[A-Za-z0-9_./-]+$/.test(p)) p = '404.html';
  const goi = { headers: {} }, doan = request.headers.get('Range');
  if (doan) goi.headers.Range = doan; // phim: trình duyệt xin từng đoạn
  let r = await fetch(kho + p + (ban ? '?v=' + ban : ''), goi), status = p === '404.html' ? 404 : r.status;
  if (!r.ok) { p = '404.html'; r = await fetch(kho + p); status = 404; }
  const duoi = p.slice(p.lastIndexOf('.') + 1);
  const h = { ...CHUNG, 'Content-Type': LOAI_TEP[duoi] || 'application/octet-stream', 'Cache-Control': duoi === 'html' || duoi === 'json' ? 'private, no-store' : 'private, max-age=86400' };
  for (const k of ['Content-Length', 'Content-Range', 'Accept-Ranges']) { const x = r.headers.get(k); if (x) h[k] = x; }
  if (!r.ok) return new Response('Không có trang này.', { status: 404, headers: { ...CHUNG, 'Content-Type': 'text/plain; charset=utf-8' } });
  return new Response(request.method === 'HEAD' ? null : r.body, { status, headers: h });
}

export async function onRequest(ctx) {
  const url = new URL(ctx.request.url);
  const [, ma = '', ...con] = url.pathname.split('/');
  if (!MA_RE.test(ma) || !bangNhau(await bam('xem:' + ma), BAM_MA)) return ctx.next();
  const goc = `/${ma}/`;
  if (url.pathname === `/${ma}`) return new Response(null, { status: 302, headers: { ...CHUNG, Location: goc } });
  const kho = `${KHO}${(await bam('kho:' + ma)).slice(0, 40)}/`, duong = con.join('/');
  const v = url.searchParams.get('v') || '', ban = /^[0-9a-f]{8}$/.test(v) ? v : ''; // đổi bản thì không lấy tệp cũ trong bộ nhớ đệm
  try {
    if (duong === 'bo-cai') return await boCai(ctx, goc, url);
    return duong.startsWith('api/') ? await api(ctx, goc, kho, duong.slice(4)) : await tep(ctx.request, kho, duong, ban);
  } catch (e) {
    console.error('xem-truoc', e);
    return loi('may_chu', 500);
  }
}
