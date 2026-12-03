import html as _h

SITE = "https://tcdcad.com"
import os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def esc(s):
    return _h.escape(s, quote=True)

NAV = {
    "vi": [("ai", "Trợ lý AI"), ("features", "Tính năng"), ("download", "Tải về"), ("@install.html", "Cài đặt"), ("@guide.html", "Hướng dẫn"), ("faq", "Hỏi đáp"), ("contact", "Liên hệ")],
    "en": [("ai", "AI assistant"), ("features", "Features"), ("download", "Download"), ("@install.html", "Install"), ("@guide.html", "Guide"), ("faq", "FAQ"), ("contact", "Contact")],
}

UI = {
    "vi": {
        "skip": "Bỏ qua, đến nội dung", "menu": "Mở menu", "home": "Trang chủ TCD CAD",
        "foot_trademark": "AutoCAD và DWG là nhãn hiệu của Autodesk, Inc. Claude là nhãn hiệu của Anthropic, PBC. TCD CAD không liên quan tới Autodesk hay Anthropic.",
        "company": "Công ty", "tax": "Mã số thuế", "addr": "Địa chỉ", "phone": "Điện thoại", "email": "Email",
        "terms": "Điều khoản sử dụng", "privacy": "Quyền riêng tư", "oss": "Thông báo mã nguồn mở", "changelog": "Nhật ký cập nhật",
        "moit_note": "", "legal_h": "Thông tin & pháp lý", "links_h": "Liên kết",
        "ogloc": "vi_VN", "site": "TCD CAD",
    },
    "en": {
        "skip": "Skip to content", "menu": "Open menu", "home": "TCD CAD home",
        "foot_trademark": "AutoCAD and DWG are trademarks of Autodesk, Inc. Claude is a trademark of Anthropic, PBC. TCD CAD is not affiliated with Autodesk or Anthropic.",
        "company": "Company", "tax": "Tax code", "addr": "Address", "phone": "Phone", "email": "Email",
        "terms": "Terms of Use", "privacy": "Privacy", "oss": "Open-source notices", "changelog": "Changelog",
        "moit_note": "", "legal_h": "Company & legal", "links_h": "Links",
        "ogloc": "en_US", "site": "TCD CAD",
    },
}


def prefix(lang):
    return "/en" if lang == "en" else ""


def url(lang, page):
    """page: '' (home) or 'terms.html' ..."""
    if page == "":
        return "/en/" if lang == "en" else "/"
    return f"{prefix(lang)}/{page}"


def shell(lang, page, title, desc, body, robots=None, og_image=True, extra_head=""):
    u = UI[lang]
    other = "en" if lang == "vi" else "vi"
    _n = lambda p: p[:-5] if p.endswith(".html") else p
    canon = SITE + _n(url(lang, page))
    alt_vi, alt_en = SITE + _n(url("vi", page)), SITE + _n(url("en", page))
    def _h(i):
        return url(lang, i[1:]) if i.startswith("@") else f'{url(lang, "")}#{i}'
    nav_links = "".join(f'<a href="{_h(i)}">{esc(t)}</a>' for i, t in NAV[lang])
    mob_links = nav_links
    robots_tag = f'<meta name="robots" content="{robots}">\n' if robots else ""
    hreflang = (
        f'<link rel="alternate" hreflang="vi" href="{alt_vi}">\n'
        f'<link rel="alternate" hreflang="en" href="{alt_en}">\n'
        f'<link rel="alternate" hreflang="x-default" href="{alt_vi}">\n'
    )
    og = (
        f'<meta property="og:type" content="website">\n'
        f'<meta property="og:site_name" content="TCD CAD">\n'
        f'<meta property="og:title" content="{esc(title)}">\n'
        f'<meta property="og:description" content="{esc(desc)}">\n'
        f'<meta property="og:url" content="{canon}">\n'
        f'<meta property="og:locale" content="{u["ogloc"]}">\n'
        f'<meta property="og:image" content="{SITE}/assets/img/og-image.png">\n'
        f'<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n'
        f'<meta name="twitter:card" content="summary_large_image">\n'
    )
    lang_vi_cur = ' aria-current="true"' if lang == "vi" else ""
    lang_en_cur = ' aria-current="true"' if lang == "en" else ""
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
{robots_tag}<meta name="theme-color" content="#0b5563">
<link rel="canonical" href="{canon}">
{hreflang}<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
{og}<link rel="preload" href="/assets/fonts/be-vietnam-pro-Regular.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/be-vietnam-pro-Bold.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/style.css?v=2">
<script src="/assets/js/lang.js"></script>
{extra_head}</head>
<body>
<a class="skip" href="#main">{u["skip"]}</a>
<header class="site-header">
  <div class="wrap">
    <div class="bar">
      <a class="brand" href="{url(lang, "")}" aria-label="{u["home"]}"><img src="/assets/img/logo.svg" width="34" height="34" alt="">TCD CAD</a>
      <nav class="nav" aria-label="Menu">{nav_links}</nav>
      <div class="lang" role="group" aria-label="Language / Ngôn ngữ"><a href="{url("vi", page)}" data-lang="vi" hreflang="vi" lang="vi"{lang_vi_cur}>VI</a><a href="{url("en", page)}" data-lang="en" hreflang="en" lang="en"{lang_en_cur}>EN</a></div>
      <button class="menu-btn" type="button" aria-expanded="false" aria-controls="mobile-nav" aria-label="{u["menu"]}"><span></span><span></span><span></span></button>
    </div>
    <nav id="mobile-nav" class="mobile-nav" aria-label="Menu">{mob_links}</nav>
  </div>
</header>
<main id="main">
{body}
</main>
{footer(lang)}
<script src="/config.js?v=2"></script>
<script src="/assets/js/main.js?v=2" defer></script>
</body>
</html>
"""


FB = "https://www.facebook.com/tcdcadsoftware"
YT = "https://www.youtube.com/channel/UCisd63kvL4A4lZr1groFISg"
SOC = 'target="_blank" rel="noopener noreferrer"'


def footer(lang):
    u = UI[lang]
    return f"""<footer class="site-footer">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <h3>{u["legal_h"]}</h3>
        <p><strong data-cfg="company.name">TCD software</strong></p>
        <p>
        <span data-needs="company.taxId" hidden>{u["tax"]}: <span data-cfg="company.taxId"></span><br></span>
        <span data-needs="company.address" hidden>{u["addr"]}: <span data-cfg="company.address"></span><br></span>
        <span data-needs="company.phone" hidden>{u["phone"]}: <a data-cfg-href="company.phone" data-cfg-kind="tel"></a><br></span>
        <span data-needs="company.email" hidden>{u["email"]}: <a data-cfg-href="company.email" data-cfg-kind="mail"></a></span></p>
        <div class="moit-slot" data-moit></div>
      </div>
      <div>
        <h3>{u["links_h"]}</h3>
        <ul class="foot-links">
          <li><a href="{url(lang, "terms.html")}">{u["terms"]}</a></li>
          <li><a href="{url(lang, "privacy.html")}">{u["privacy"]}</a></li>
          <li><a href="{url(lang, "open-source.html")}">{u["oss"]}</a></li>
          <li><a href="{url(lang, "changelog.html")}">{u["changelog"]}</a></li>
          <li><a href="{FB}" {SOC}>Facebook</a></li>
          <li><a href="{YT}" {SOC}>YouTube</a></li>
        </ul>
      </div>
    </div>
    <p class="legal-note">{u["foot_trademark"]}</p>
    <p class="small">© 2026 TCD CAD</p>
  </div>
</footer>"""


def write(path, content):
    full = f"{ROOT}/{path}"
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)
