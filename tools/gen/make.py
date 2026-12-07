"""Sinh lại các trang HTML (VI + EN) của website. Chạy từ bất kỳ đâu:  python3 tools/gen/make.py
Chỉ dùng thư viện chuẩn của Python. Sửa NỘI DUNG trong home.py / tools.py / legal.py rồi chạy lại,
đừng sửa tay các tệp .html được sinh (sẽ bị ghi đè)."""
import os, sys
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import home, tools, legal, ai, install, mua
from common import write, prefix

write("index.html", home.home("vi")); write("en/index.html", home.home("en"))
write("guide.html", home.guide("vi")); write("ai.html", ai.ai_page("vi")); write("en/ai.html", ai.ai_page("en")); write("install.html", install.install_page("vi")); write("en/install.html", install.install_page("en")); write("en/guide.html", home.guide("en"))
for lg in ("vi", "en"):
    p = prefix(lg)
    for s in tools.PUBLIC:
        write(f"{p[1:] + '/' if lg == 'en' else ''}tools/{s}.html", tools.tool_page(lg, s))
    pre = (p[1:] + "/") if lg == "en" else ""
    write(pre + "terms.html", legal.terms(lg)); write(pre + "privacy.html", legal.privacy(lg))
    write(pre + "open-source.html", legal.oss(lg)); write(pre + "changelog.html", legal.changelog(lg))
write("mua.html", mua.mua_page("vi")); write("en/mua.html", mua.mua_page("en"))  # B-05: noindex, chưa vào menu và sitemap
write("404.html", legal.notfound())
print("Đã sinh lại các trang.")
