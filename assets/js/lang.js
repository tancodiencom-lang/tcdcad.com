/* Chọn ngôn ngữ: chạy sớm trong <head>. Chỉ lưu lựa chọn trong localStorage của trình duyệt. */
(function () {
  'use strict';
  var KEY = 'tcd_lang';
  var root = document.documentElement;
  var pageLang = root.lang === 'en' ? 'en' : 'vi';
  var path = location.pathname;
  var stored = null;
  try { stored = localStorage.getItem(KEY); } catch (e) { /* bỏ qua */ }
  if (stored !== 'vi' && stored !== 'en') stored = null;

  function counterpart(p) {
    if (p === '/en' || p.indexOf('/en/') === 0) { var r = p.replace(/^\/en/, ''); return r === '' ? '/' : r; }
    return p === '/' ? '/en/' : '/en' + p;
  }

  document.addEventListener('click', function (ev) {
    var a = ev.target && ev.target.closest ? ev.target.closest('a[data-lang]') : null;
    if (!a) return;
    try { localStorage.setItem(KEY, a.getAttribute('data-lang')); } catch (e) { /* bỏ qua */ }
  });

  if (root.hasAttribute('data-nolangswitch')) return;
  var want = stored;
  if (!want) {
    // Lần đầu: chỉ tự chuyển ở trang chủ, theo ngôn ngữ trình duyệt; không áp dụng cho trình thu thập/kiểm thử tự động.
    var isHome = path === '/' || path === '/index.html' || path === '/en' || path === '/en/' || path === '/en/index.html';
    var bot = /bot|crawl|spider|slurp|lighthouse|headless|preview/i.test(navigator.userAgent || '');
    if (!isHome || bot) return;
    var nl = ((navigator.languages && navigator.languages[0]) || navigator.language || 'vi').toLowerCase();
    want = nl.indexOf('vi') === 0 ? 'vi' : 'en';
  }
  if (want !== pageLang) {
    location.replace(counterpart(path) + location.search + location.hash);
  }
})();
