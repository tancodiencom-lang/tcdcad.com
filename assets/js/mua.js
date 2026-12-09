/* TCD CAD – trang Đặt mua (B-05). JavaScript thuần, không thư viện, không theo dõi.
   Lấy gói từ /api/dat-mua; gửi đơn; hiện số tiền, tài khoản, nội dung chuyển khoản và mã QR. */
(function () {
  'use strict';
  var form = document.querySelector('form[data-mua]');
  if (!form) return;
  var cfg = window.TCD_CONFIG || {};
  var lang = document.documentElement.lang === 'en' ? 'en' : 'vi';
  var MSG = {
    vi: {
      goi: 'Vui lòng chọn một gói.', email: 'Email chưa đúng định dạng.', consent: 'Vui lòng tick đồng ý trước khi đặt.',
      captcha: 'Vui lòng hoàn tất bước xác nhận không phải máy tự động.', sending: 'Đang gửi đơn…',
      err: 'Chưa đặt được. Vui lòng thử lại sau ít phút.', limit: 'Bạn gửi quá nhiều lần. Vui lòng thử lại sau ít phút.',
      nocfg: 'Chức năng đặt mua đang được thiết lập. Vui lòng thử lại sau.', closed: 'Chưa mở bán trên website.',
      plan: 'Gói này không còn bán. Vui lòng tải lại trang.',
      pending: 'Email này đã có nhiều đơn chờ chuyển khoản. Vui lòng chuyển khoản đơn cũ hoặc liên hệ công ty.',
      busy: 'Hôm nay đã nhận quá nhiều đơn. Vui lòng đặt lại ngày mai hoặc liên hệ công ty.',
      thang: function (n) { return n % 12 === 0 ? (n / 12) + ' năm' : n + ' tháng'; },
      may: function (n) { return n + ' máy'; }
    },
    en: {
      goi: 'Please choose a plan.', email: 'The email format looks wrong.', consent: 'Please tick the consent box first.',
      captcha: 'Please complete the human check first.', sending: 'Sending order…',
      err: 'Could not place the order. Please try again in a few minutes.', limit: 'Too many attempts. Please try again in a few minutes.',
      nocfg: 'Ordering is being set up. Please try again later.', closed: 'Online sales have not opened yet.',
      plan: 'This plan is no longer offered. Please reload the page.',
      pending: 'This email already has several orders waiting for payment. Please pay an earlier order or contact us.',
      busy: 'Too many orders today. Please order again tomorrow or contact us.',
      thang: function (n) { return n % 12 === 0 ? (n / 12) + (n === 12 ? ' year' : ' years') : n + (n === 1 ? ' month' : ' months'); },
      may: function (n) { return n + (n === 1 ? ' computer' : ' computers'); }
    }
  }[lang];

  function $(sel) { return document.querySelector(sel); }
  function tien(n) { return lang === 'en' ? 'VND ' + n.toLocaleString('en-US') : n.toLocaleString('vi-VN') + ' đ'; }
  // «1 năm, 1 máy»; tên gói chưa nói thời hạn thì thêm («Gói A · 1 năm, 1 máy»).
  function tenGoi(ten, g) { var t = MSG.thang(g.thang); return ten + (ten.indexOf(t) >= 0 ? '' : ' · ' + t) + ', ' + MSG.may(g.so_may); }
  var msg = form.querySelector('.form-msg');
  function say(t, cls) { msg.textContent = t; msg.className = 'form-msg' + (cls ? ' ' + cls : ''); }

  // 1. Gói đang bán
  fetch('/api/dat-mua', { cache: 'no-cache' }).then(function (r) { return r.json(); }).then(function (j) {
    $('[data-mua-tt]').hidden = true;
    if (!j || !j.ok || !j.mo_ban || !j.goi || !j.goi.length) { $('[data-mua-dong]').hidden = false; return; }
    var list = form.querySelector('[data-goi-list]');
    j.goi.forEach(function (g, i) {
      var lb = document.createElement('label'); lb.className = 'goi-item';
      var ip = document.createElement('input'); ip.type = 'radio'; ip.name = 'goi'; ip.value = g.ma; if (i === 0) ip.checked = true;
      var ten = document.createElement('span'); ten.className = 'goi-ten';
      ten.textContent = tenGoi(lang === 'en' ? g.ten_en || g.ten : g.ten, g);
      var gia = document.createElement('span'); gia.className = 'goi-gia'; gia.textContent = tien(g.gia);
      lb.appendChild(ip); lb.appendChild(ten); lb.appendChild(gia); list.appendChild(lb);
    });
    form.hidden = false;
  }).catch(function () { $('[data-mua-tt]').hidden = true; $('[data-mua-loi]').hidden = false; });

  // 2. Turnstile (chống máy tự động), nạp khi khách bắt đầu điền
  var siteKey = cfg.turnstileSiteKey ? String(cfg.turnstileSiteKey) : '';
  var box = form.querySelector('[data-turnstile]'), token = '', widget = null, started = false, tsLoading = null;
  function loadTurnstile() {
    if (window.turnstile) return Promise.resolve();
    if (tsLoading) return tsLoading;
    tsLoading = new Promise(function (res, rej) {
      var s = document.createElement('script');
      s.src = 'https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit';
      s.async = true; s.onload = res; s.onerror = rej; document.head.appendChild(s);
    });
    return tsLoading;
  }
  function startTs() {
    if (started || !siteKey || !box) return; started = true;
    loadTurnstile().then(function () {
      widget = window.turnstile.render(box, {
        sitekey: siteKey, language: lang,
        callback: function (t) { token = t; }, 'expired-callback': function () { token = ''; }, 'error-callback': function () { token = ''; }
      });
    }).catch(function () { started = false; });
  }
  form.addEventListener('focusin', startTs);

  // 3. Gửi đơn, hiện thông tin chuyển khoản
  function hien(d) {
    var o = {
      don: d.ma_don, goi: tenGoi(lang === 'en' ? d.ten_goi_en || d.ten_goi : d.ten_goi, d),
      tien: tien(d.so_tien), nh: d.ngan_hang, stk: d.so_tai_khoan, ctk: d.ten_tai_khoan, nd: d.noi_dung
    };
    Object.keys(o).forEach(function (k) { var el = document.querySelector('[data-ck="' + k + '"]'); if (el) el.textContent = o[k]; });
    var qr = $('[data-ck-qr]');
    if (d.qr) { qr.src = d.qr; qr.hidden = false; }
    form.hidden = true;
    var ck = $('[data-ck-box]'); ck.hidden = false; ck.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }

  form.addEventListener('submit', function (ev) {
    ev.preventDefault();
    var chon = form.querySelector('input[name=goi]:checked');
    if (!chon) { say(MSG.goi, 'err'); return; }
    var email = form.elements.email.value.trim();
    if (!(/^[^\s@]+@[^\s@.]+(\.[^\s@.]+)+$/.test(email) && email.length <= 254)) { say(MSG.email, 'err'); form.elements.email.focus(); return; }
    if (!form.elements.consent.checked) { say(MSG.consent, 'err'); return; }
    if (siteKey && !token) { startTs(); say(MSG.captcha, 'err'); return; }
    var btn = form.querySelector('button[type=submit]'); btn.disabled = true; say(MSG.sending);
    var body = {
      goi: chon.value, email: email, ten: form.elements.ten.value.trim(), dien_thoai: form.elements.dien_thoai.value.trim(),
      lang: lang, consent: true, ban_dong_y: form.elements.consent.getAttribute('data-ban') || '', website: form.elements.website.value, token: token
    };
    fetch('/api/dat-mua', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) })
      .then(function (r) { return r.json().catch(function () { return {}; }).then(function (j) { return { s: r.status, j: j }; }); })
      .then(function (x) {
        if (x.j && x.j.ok) { say(''); hien(x.j); return; }
        var e = x.j && x.j.error;
        say(e === 'not_configured' ? MSG.nocfg : e === 'not_open' ? MSG.closed : e === 'invalid_plan' ? MSG.plan
          : e === 'invalid_email' ? MSG.email : e === 'turnstile_failed' ? MSG.captcha : e === 'too_many_pending' ? MSG.pending
          : e === 'busy' ? MSG.busy : x.s === 429 ? MSG.limit : MSG.err, 'err');
      })
      .catch(function () { say(MSG.err, 'err'); })
      .then(function () { btn.disabled = false; token = ''; if (widget !== null && window.turnstile) { try { window.turnstile.reset(widget); } catch (e) { /* bỏ qua */ } } });
  });
})();
