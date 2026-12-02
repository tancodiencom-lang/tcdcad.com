"""Kiểm tra website trước khi mở PR: HTML hợp lệ, id trùng, liên kết hỏng, chữ cấm.
Cần: pip install beautifulsoup4 lxml html5lib   Chạy:  python3 tools/gen/kiem_tra.py"""
import os, glob, re, sys
import html5lib
from bs4 import BeautifulSoup
sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(ROOT)
CAM = [r"\bRust\b", r"SmartScreen", r"giống AutoCAD", r"thay thế AutoCAD", r"AutoCAD giá rẻ", r"chính xác tuyệt đối", r"đạt chuẩn"]
bad = 0
for p in sorted(glob.glob("**/*.html", recursive=True)):
    if p.startswith("tools/gen"): continue
    src = open(p, encoding="utf-8").read(); soup = BeautifulSoup(src, "lxml")
    parser = html5lib.HTMLParser(strict=False); parser.parse(src); errs = list(parser.errors)
    ids = [t["id"] for t in soup.find_all(id=True)]
    if len(ids) != len(set(ids)): errs.append("id trùng")
    for t in soup.find_all(["a", "link", "script", "img"]):
        u = t.get("href") or t.get("src")
        if not u or u.startswith(("http", "mailto", "tel")): continue
        path, _, frag = u.partition("#"); f = path.split("?")[0].lstrip("/")
        if u.startswith("#"): f = p
        elif f == "" or f.endswith("/"): f += "index.html"
        if not os.path.exists(f): errs.append(("hỏng", u)); continue
        if frag and f.endswith(".html"):
            ids2 = [x["id"] for x in BeautifulSoup(open(f, encoding="utf-8").read(), "lxml").find_all(id=True)]
            if frag not in ids2: errs.append(("neo", u))
    for pat in CAM:
        if re.search(pat, src): errs.append(("chữ cấm", pat))
    if errs: bad += 1; print(p, errs)
print("Trang lỗi:", bad); sys.exit(1 if bad else 0)
