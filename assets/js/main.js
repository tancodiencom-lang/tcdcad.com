/* TCD CAD – mã giao diện (JavaScript thuần, không thư viện, không theo dõi) */
(function () {
  'use strict';
  var cfg = window.TCD_CONFIG || {};
  var lang = document.documentElement.lang === 'en' ? 'en' : 'vi';
  var MSG = {
    vi: {
      soon: 'Sắp có', dl: 'Tải bản miễn phí', na: '—',
      ok: 'Đã ghi nhận. Cảm ơn bạn! Chúng tôi sẽ báo khi có thông tin.',
      email: 'Email chưa đúng định dạng.', consent: 'Vui lòng tick đồng ý trước khi gửi.',
      captcha: 'Vui lòng hoàn tất bước xác nhận không phải máy tự động.',
      err: 'Chưa gửi được. Vui lòng thử lại sau ít phút.',
      limit: 'Bạn gửi quá nhiều lần. Vui lòng thử lại sau ít phút.',
      nocfg: 'Chức năng đăng ký đang được thiết lập. Vui lòng thử lại sau.',
      short: 'Vui lòng nhập nội dung (ít nhất 5 ký tự).', okfb: 'Đã nhận phản hồi. Cảm ơn bạn đã góp ý!',
      sending: 'Đang gửi…', noRel: 'Chưa có bản phát hành công khai.', loadErr: 'Không tải được nhật ký cập nhật.'
    },
    en: {
      soon: 'Coming soon', dl: 'Download free version', na: '—',
      ok: 'Recorded. Thank you! We will let you know when there is news.',
      email: 'The email format looks wrong.', consent: 'Please tick the consent box first.',
      captcha: 'Please complete the human check first.',
      err: 'Could not send. Please try again in a few minutes.',
      limit: 'Too many attempts. Please try again in a few minutes.',
      nocfg: 'Sign-up is being set up. Please try again later.',
      short: 'Please write a message (at least 5 characters).', okfb: 'Feedback received. Thank you!',
      sending: 'Sending…', noRel: 'No public release yet.', loadErr: 'Could not load the changelog.'
    }
  }[lang];
  var locale = lang === 'en' ? 'en-US' : 'vi-VN';

  function get(path) {
    return path.split('.').reduce(function (o, k) { return o == null ? undefined : o[k]; }, cfg);
  }
  function filled(v) {
    return v !== undefined && v !== null && String(v).trim() !== '' && String(v).indexOf('[') === -1;
  }
  function $all(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }

  /* 1. Điền thông tin từ config.js */
  $all('[data-cfg]').forEach(function (el) {
    var v = get(el.getAttribute('data-cfg'));
    if (v === undefined || v === null || String(v).trim() === '' || String(v).indexOf('[') !== -1) return; // bỏ qua chữ giữ chỗ kiểu [CẦN ĐIỀN]
    if (el.getAttribute('data-cfg-format') === 'number' && typeof v === 'number') v = v.toLocaleString(locale);
    el.textContent = String(v);
  });
  $all('[data-cfg-href]').forEach(function (el) {
    var v = get(el.getAttribute('data-cfg-href'));
    if (!filled(v)) { el.removeAttribute('href'); el.classList.add('pending'); return; }
    v = String(v).trim();
    var kind = el.getAttribute('data-cfg-kind');
    if (kind === 'mail') { el.setAttribute('href', 'mailto:' + v); el.textContent = v; }
    else if (kind === 'tel') { el.setAttribute('href', 'tel:' + v.replace(/[^\d+]/g, '')); el.textContent = v; }
    else if (kind === 'zalo') {
      var url = /^https:\/\//.test(v) ? v : 'https://zalo.me/' + v.replace(/[^\d]/g, '');
      el.setAttribute('href', url); el.textContent = /^https:\/\//.test(v) ? 'Zalo' : 'Zalo ' + v;
    } else if (/^https:\/\//.test(v)) { el.setAttribute('href', v); }
  });
  $all('[data-needs]').forEach(function (el) { if (filled(get(el.getAttribute('data-needs')))) el.hidden = false; });
  var slot = document.querySelector('[data-moit]');
  if (slot && filled(get('moit.logo'))) {
    var img = new Image();
    img.src = String(get('moit.logo'));
    img.alt = lang === 'en' ? 'Notified to the Ministry of Industry and Trade' : 'Đã thông báo Bộ Công Thương';
    img.width = 150; img.height = 56;
    var link = filled(get('moit.url')) ? document.createElement('a') : null;
    if (link) { link.href = String(get('moit.url')); link.rel = 'noopener'; link.appendChild(img); slot.appendChild(link); }
    else slot.appendChild(img);
  }

  /* 2. Menu điện thoại */
  var mb = document.querySelector('.menu-btn'), mn = document.getElementById('mobile-nav');
  if (mb && mn) {
    mb.addEventListener('click', function () {
      var open = mn.classList.toggle('open');
      mb.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    mn.addEventListener('click', function (e) {
      if (e.target.tagName === 'A') { mn.classList.remove('open'); mb.setAttribute('aria-expanded', 'false'); }
    });
  }

  /* 3. Nút tải */
  var hasDl = filled(cfg.downloadUrl) && /^https:\/\//.test(String(cfg.downloadUrl));
  /* Bộ cài chính thức đi qua /tai để đếm lượt tải (không lưu thông tin cá nhân) */
  var dlHref = String(cfg.downloadUrl);
  /* Trang web dẫn khách tới (chỉ tên miền hoặc utm_source), nhớ trong phiên duyệt web này */
  var nguon = '', lanDau = 0;
  try {
    nguon = new URLSearchParams(location.search).get('utm_source') || '';
    if (!nguon && document.referrer) {
      var h = new URL(document.referrer).hostname;
      if (h !== location.hostname) nguon = h;
    }
    if (nguon) sessionStorage.setItem('tcd_nguon', nguon);
    else nguon = sessionStorage.getItem('tcd_nguon') || '';
    if (!sessionStorage.getItem('tcd_vao')) { lanDau = 1; sessionStorage.setItem('tcd_vao', '1'); }
  } catch (e) { /* trình duyệt chặn: bỏ qua */ }
  if (dlHref === 'https://dl.tcdcad.com/TCD_CAD_Setup_Latest.exe') {
    dlHref = '/tai?l=' + ((document.documentElement.lang || 'vi').slice(0, 2) === 'en' ? 'en' : 'vi');
    if (nguon) dlHref += '&r=' + encodeURIComponent(nguon.slice(0, 60));
  }

  /* 3a. Đếm lượt xem trang (/api/xem): chỉ gửi tên trang, nguồn, có phải trang đầu của phiên không.
     Không cookie. Máy của mình mở một lần https://tcdcad.com/?khong-dem=1 thì từ đó không đếm nữa (=0 thì đếm lại). */
  try {
    var kd = new URLSearchParams(location.search).get('khong-dem');
    if (kd === '1') localStorage.setItem('tcd_khong_dem', '1');
    if (kd === '0') localStorage.removeItem('tcd_khong_dem');
    if (!localStorage.getItem('tcd_khong_dem') && !navigator.webdriver && navigator.sendBeacon) {
      navigator.sendBeacon('/api/xem', JSON.stringify({ t: location.pathname, r: nguon.slice(0, 60), v: lanDau }));
    }
  } catch (e) { /* đếm không được thì thôi */ }
  $all('[data-download]').forEach(function (a) {
    if (hasDl) { a.setAttribute('href', dlHref); a.textContent = MSG.dl; a.removeAttribute('aria-disabled'); }
    else { a.setAttribute('href', '#download'); a.setAttribute('aria-disabled', 'true'); a.textContent = MSG.soon; }
  });
  $all('[data-when="no-download"]').forEach(function (el) { el.hidden = hasDl; });
  $all('[data-when="has-download"]').forEach(function (el) { el.hidden = !hasDl; });

  /* 3b. Video giới thiệu: chỉ nạp khung YouTube (không cookie) khi người xem bấm phát */
  var dv = (cfg.demoVideo || {})[lang];
  $all('[data-video]').forEach(function (fig) {
    var ma = fig.getAttribute('data-yt') || dv;       // phim quảng bá ghi sẵn mã; khung còn lại lấy ở config.js
    if (!ma || !/^[A-Za-z0-9_-]{11}$/.test(String(ma))) return;
    fig.hidden = false;
    var btn = fig.querySelector('button');
    btn.addEventListener('click', function () {
      var f = document.createElement('iframe');
      f.src = 'https://www.youtube-nocookie.com/embed/' + ma + '?autoplay=1&rel=0';
      f.title = btn.getAttribute('data-title') || 'Video';
      f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
      f.setAttribute('allowfullscreen', '');
      fig.querySelector('.vbox').innerHTML = '';
      fig.querySelector('.vbox').appendChild(f);
    });
  });

  /* 4. Thông tin phiên bản */
  function fmtSize(n) { return (n / 1048576).toLocaleString(locale, { maximumFractionDigits: 1 }) + ' MB'; }
  function fmtDate(s) {
    var d = new Date(s + 'T00:00:00');
    return isNaN(d) ? s : d.toLocaleDateString(locale, { year: 'numeric', month: '2-digit', day: '2-digit' });
  }
  if (document.querySelector('[data-v]')) {
    fetch('/version.json', { cache: 'no-cache' }).then(function (r) { return r.json(); }).then(function (v) {
      var map = {
        version: v.version || null,
        date: v.date ? fmtDate(v.date) : null,
        size: typeof v.size_bytes === 'number' && v.size_bytes > 0 ? fmtSize(v.size_bytes) : null,
        sha256: v.sha256 || null
      };
      $all('[data-v]').forEach(function (el) {
        var val = map[el.getAttribute('data-v')];
        el.textContent = val || MSG.na;
      });
    }).catch(function () { /* giữ dấu — */ });
  }

  /* 5. Nhật ký cập nhật */
  var cl = document.getElementById('changelog');
  if (cl) {
    fetch('/changelog.json', { cache: 'no-cache' }).then(function (r) { return r.json(); }).then(function (list) {
      cl.textContent = '';
      if (!Array.isArray(list) || !list.length) { var p = document.createElement('p'); p.textContent = MSG.noRel; cl.appendChild(p); return; }
      list.forEach(function (e) {
        var box = document.createElement('article'); box.className = 'rel';
        var h = document.createElement('h2'); h.textContent = (lang === 'en' ? 'Version ' : 'Phiên bản ') + e.version; box.appendChild(h);
        var t = document.createElement('time'); t.setAttribute('datetime', e.date); t.textContent = fmtDate(e.date); box.appendChild(t);
        var ul = document.createElement('ul');
        (e[lang] || e.vi || []).forEach(function (line) { var li = document.createElement('li'); li.textContent = line; ul.appendChild(li); });
        box.appendChild(ul); cl.appendChild(box);
      });
    }).catch(function () { cl.textContent = MSG.loadErr; });
  }

  /* 6. Biểu mẫu nhận email */
  var tsLoading = null;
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
  var siteKey = filled(cfg.turnstileSiteKey) ? String(cfg.turnstileSiteKey) : '';

  $all('form[data-waitlist], form[data-feedback]').forEach(function (form) {
    var isFb = form.hasAttribute('data-feedback');
    var msg = form.querySelector('.form-msg'), box = form.querySelector('[data-turnstile]');
    var token = '', widget = null, started = false;
    function say(t, cls) { msg.textContent = t; msg.className = 'form-msg' + (cls ? ' ' + cls : ''); }
    function startTs() {
      if (started || !siteKey || !box) return; started = true;
      loadTurnstile().then(function () {
        widget = window.turnstile.render(box, {
          sitekey: siteKey, language: lang === 'en' ? 'en' : 'vi',
          callback: function (t) { token = t; }, 'expired-callback': function () { token = ''; }, 'error-callback': function () { token = ''; }
        });
      }).catch(function () { started = false; });
    }
    form.addEventListener('focusin', startTs);
    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var email = form.elements.email.value.trim();
      var okMail = /^[^\s@]+@[^\s@.]+(\.[^\s@.]+)+$/.test(email) && email.length <= 254;
      var nd = isFb ? form.elements.noi_dung.value.trim() : '';
      if (isFb) {
        if (nd.length < 5) { say(MSG.short, 'err'); form.elements.noi_dung.focus(); return; }
        if (email && !okMail) { say(MSG.email, 'err'); form.elements.email.focus(); return; }
      } else if (!okMail) { say(MSG.email, 'err'); form.elements.email.focus(); return; }
      if (!form.elements.consent.checked) { say(MSG.consent, 'err'); return; }
      if (siteKey && !token) { startTs(); say(MSG.captcha, 'err'); return; }
      var btn = form.querySelector('button[type=submit]'); btn.disabled = true; say(MSG.sending);
      var body = isFb
        ? { loai: form.elements.loai.value, noi_dung: nd, email: email, lang: lang, consent: true, website: form.elements.website.value, token: token }
        : { email: email, goi: form.getAttribute('data-goi'), lang: lang, consent: true, website: form.elements.website.value, token: token };
      fetch(isFb ? '/api/feedback' : '/api/subscribe', {
        method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body)
      }).then(function (r) { return r.json().catch(function () { return {}; }).then(function (j) { return { s: r.status, j: j }; }); })
        .then(function (x) {
          if (x.j && x.j.ok) { say(isFb ? MSG.okfb : MSG.ok, 'ok'); form.classList.add('done'); return; }
          var e = x.j && x.j.error;
          say(e === 'not_configured' ? MSG.nocfg : x.s === 429 ? MSG.limit : e === 'invalid_email' ? MSG.email : e === 'invalid_message' ? MSG.short : e === 'turnstile_failed' ? MSG.captcha : MSG.err, 'err');
        })
        .catch(function () { say(MSG.err, 'err'); })
        .then(function () { btn.disabled = false; token = ''; if (widget !== null && window.turnstile) { try { window.turnstile.reset(widget); } catch (e) { /* bỏ qua */ } } });
    });
  });
})();
