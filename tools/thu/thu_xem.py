"""Chạy bài thử bộ đếm lượt xem /api/xem (thu_xem.js) bằng Edge không giao diện, không cần Cloudflare hay Node.
  python -X utf8 tools/thu/thu_xem.py
Nhúng functions/api/xem.js (bỏ chữ export) rồi thu_xem.js vào một trang tạm, in kết quả; mã thoát 1 khi có bài hỏng.
Cách chạy giống thu_dat_mua.py."""
import html, pathlib, re, subprocess, sys, tempfile, time

GOC = pathlib.Path(__file__).resolve().parent
WEB = GOC.parent.parent
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"


def doc(p):
    return p.read_text(encoding="utf-8").replace("</script", r"<\/script")


ham = re.sub(r"^export ", "", doc(WEB / "functions" / "api" / "xem.js"), flags=re.M)
trang = ('<!doctype html><meta charset="utf-8"><pre id="kq"></pre>\n'
         "<script>window.onerror = function (m, f, l) { document.getElementById('kq').textContent += 'LỖI NẠP dòng ' + l + ': ' + m + '\\n'; };</script>\n"
         f"<script>\n{ham}\n</script>\n<script>\n{doc(GOC / 'thu_xem.js')}\n</script>\n")
with tempfile.TemporaryDirectory(prefix="tcdcad_thu_xem_", ignore_cleanup_errors=True) as tm:
    tm = pathlib.Path(tm)
    (tm / "thu.html").write_text(trang, encoding="utf-8")
    lenh = (f"Start-Process -FilePath '{EDGE}' -Wait -RedirectStandardOutput '{tm / 'ra.html'}' "
            f"-RedirectStandardError '{tm / 'loi.txt'}' -ArgumentList @('--headless','--disable-gpu','--no-first-run',"
            f"'--user-data-dir={tm / 'ho_so'}','--virtual-time-budget=20000','--dump-dom','{(tm / 'thu.html').as_uri()}')")
    subprocess.run(["powershell", "-NoProfile", "-Command", lenh], timeout=180)
    for _ in range(120):
        dom = (tm / "ra.html").read_text(encoding="utf-8", errors="replace")
        if "</html>" in dom:
            break
        time.sleep(0.5)
m = re.search(r'<pre id="kq">(.*?)</pre>', dom, re.S)
kq = html.unescape(m[1]).strip() if m else "Không đọc được kết quả từ Edge."
print(kq)
dong = kq.splitlines()
sys.exit(0 if dong and dong[-1].startswith("ĐẠT") and "LỖI NẠP" not in kq else 1)
