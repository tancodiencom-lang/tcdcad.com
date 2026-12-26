from common import *
from ai import ol


def fig(n, w, h, alt):
    return f'<figure class="shot step-img"><img src="/assets/img/cai-{n}.webp" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{esc(alt)}"></figure>'


I = {
"vi": dict(
    title="Hướng dẫn cài đặt TCD CAD – từng bước có ảnh",
    desc="Cách cài TCD CAD trên Windows từng bước có ảnh, và cách xử lý khi Windows hiện hộp xanh cảnh báo “Windows protected your PC”.",
    h1="Hướng dẫn cài đặt", lead="Từng bước có ảnh, và cách xử lý khi Windows hiện cảnh báo.",
    secs=[
        ("Trước khi cài", "<p>Tải TCD CAD ở mục <a href=\"/#download\">Tải về</a> trên trang chủ. Nên kiểm tra mã SHA-256 của tệp tải về theo <a href=\"/guide.html\">Hướng dẫn</a> trước khi cài. Ảnh dưới đây chụp bộ cài tiếng Anh của Windows; màn hình của bạn có thể khác đôi chút.</p>"),
        ("Nếu Chrome chặn tệp tải về", "<p>Bộ cài còn mới, ít người tải và chưa có chữ ký số, nên Chrome có thể xếp vào loại tệp đáng nghi (tệp ít gặp hoặc lạ) và báo đã chặn tệp thay vì lưu (bản tiếng Anh ghi <strong>Suspicious download blocked</strong>). Chỉ làm tiếp khi bạn tải bộ cài từ tcdcad.com:</p>"
            + ol(["Bấm <strong>Ctrl+J</strong> để mở danh sách tệp đã tải xuống của Chrome.",
                  "Ở dòng tệp TCD CAD, chọn <strong>Tải tệp đáng ngờ xuống</strong> (Download suspicious file).",
                  "Kiểm tra mã SHA-256 của tệp theo <a href=\"/guide.html\">Hướng dẫn</a>. Khớp thì giải nén và cài; khác thì xoá tệp và tải lại."])
            + "<p>Không cần tắt tính năng bảo vệ nào của Chrome.</p>"),
        ("Giải nén tệp tải về", "<p>Tệp tải về là một tệp nén <span class=\"code\">TCD_CAD_Setup_…zip</span>. Bên trong có bộ cài và lối tắt <strong>Hướng dẫn cài đặt</strong> mở lại trang này.</p>"
            + ol(["Bấm chuột phải vào tệp <span class=\"code\">TCD_CAD_Setup_…zip</span> vừa tải, chọn <strong>Extract All</strong> (Giải nén tất cả), rồi bấm <strong>Extract</strong> (Giải nén).",
                  "Thư mục vừa giải nén mở ra, có hai tệp: bộ cài <span class=\"code\">TCD_CAD_Setup_…exe</span> và lối tắt <strong>Hướng dẫn cài đặt</strong>.",
                  "Bấm đúp vào bộ cài để cài. Windows có thể hiện cảnh báo: xem các mục dưới đây."])),
        ("Nếu Windows hiện hộp xanh “Windows protected your PC”", "<p>Bộ cài bản beta chưa có chữ ký số của nhà phát hành, nên khi chạy lần đầu Windows có thể hiện hộp xanh cảnh báo và ghi “Unknown publisher”. Đây là cách Windows xử lý mọi phần mềm chưa có chữ ký hoặc còn ít người dùng, không có nghĩa là tệp bị lỗi. Chỉ làm tiếp khi bạn tải bộ cài từ tcdcad.com và mã SHA-256 khớp.</p>"
            + ol(["Ở hộp xanh, <strong>chưa</strong> có nút chạy. Bấm chữ <strong>More info</strong> (Thông tin thêm) ở góc trái, chỗ mũi tên vàng.", "Một nút mới hiện ra. Bấm <strong>Run anyway</strong> (Vẫn chạy) ở góc dưới bên phải.", "Bộ cài mở ra. Làm tiếp các bước bên dưới."])
            + fig(6, 557, 532, "Hộp xanh Windows protected your PC, mũi tên chỉ vào More info") + fig(7, 1000, 836, "Sau khi bấm More info, bấm Run anyway")
            + "<p>Nếu hai mã SHA-256 khác nhau, đừng bấm Run anyway: hãy xoá tệp và tải lại. Không cần tắt tính năng bảo vệ nào của Windows. Nếu máy do cơ quan quản lý và không có nút Run anyway, hãy hỏi người phụ trách máy.</p>"),
        ("Nếu bấm bộ cài mà không thấy gì", "<p>Vì bộ cài chưa có chữ ký số, Windows hoặc phần mềm diệt virus có thể giữ tệp lại để kiểm tra, hoặc chặn mà không báo. Hãy làm lần lượt:</p>"
            + ol(["Chờ khoảng 1 phút, đừng bấm lại nhiều lần. Xem thanh tác vụ có hiện biểu tượng bộ cài không.",
                  "Mở <strong>Bảo mật Windows</strong> (Windows Security) → <strong>Bảo vệ khỏi vi-rút và mối đe dọa</strong> (Virus &amp; threat protection) → <strong>Lịch sử bảo vệ</strong> (Protection history). Nếu thấy bộ cài TCD CAD bị chặn hoặc bị cách ly, hãy kiểm tra mã SHA-256 trước; khớp thì mới chọn cho phép (Allow) hoặc khôi phục (Restore).",
                  "Nếu máy có phần mềm diệt virus khác, mở phần mềm đó và xem mục cách ly (Quarantine).",
                  "Mở <strong>Task Manager</strong> (bấm Ctrl+Shift+Esc). Nếu thấy bộ cài TCD CAD đang chạy mà không có cửa sổ, chọn nó, bấm <strong>End task</strong>, rồi chạy lại bộ cài."])
            + "<p>Không cần tắt tính năng bảo vệ nào. Vẫn không được thì gửi tin ở mục <a href=\"/#contact\">Liên hệ</a>, kèm ảnh màn hình Lịch sử bảo vệ.</p>"),
        ("Bước 1. Chấp nhận điều khoản", "<p>Đọc Điều khoản sử dụng, chọn <strong>I accept the agreement</strong> (Tôi đồng ý) rồi bấm <strong>Next</strong>.</p>" + fig(1, 604, 469, "Màn hình điều khoản của bộ cài, chọn I accept the agreement")),
        ("Bước 2. Đọc thông tin bản beta", "<p>Đây là bản beta miễn phí cho cá nhân, dùng được cả khi làm nghề. Hãy đọc kỹ lưu ý về lưu tệp DWG: sao lưu bản gốc trước khi mở, dùng “Lưu thành” để lưu ra tệp mới, kiểm tra tệp trước khi gửi đi hoặc đem thi công. Bấm <strong>Next</strong>.</p>" + fig(2, 593, 460, "Màn hình thông tin bản beta")),
        ("Bước 3. Chọn công việc thêm", "<p>Ô <strong>Dùng TCD CAD làm ứng dụng mặc định mở tệp .dwg và .dxf</strong> đang được chọn sẵn. Bỏ chọn nếu bạn muốn giữ ứng dụng hiện tại. Bấm <strong>Next</strong>.</p>" + fig(3, 591, 458, "Màn hình chọn công việc thêm")),
        ("Bước 4. Cài đặt", "<p>Kiểm tra lại lựa chọn rồi bấm <strong>Install</strong>. Việc cài thường xong trong ít phút.</p>" + fig(4, 594, 458, "Màn hình sẵn sàng cài đặt")),
        ("Bước 5. Hoàn tất", "<p>Giữ ô <strong>Mở TCD CAD</strong> rồi bấm <strong>Finish</strong> để mở phần mềm. Nếu muốn đặt TCD CAD làm ứng dụng mặc định mà Windows vẫn giữ ứng dụng cũ, chọn ô thứ hai để mở trang cài đặt của Windows.</p>" + fig(5, 590, 460, "Màn hình hoàn tất cài đặt")),
        ("Cần hỗ trợ?", "<p>Xem thêm <a href=\"/guide.html\">Hướng dẫn</a> hoặc gửi tin ở mục <a href=\"/#contact\">Liên hệ</a>, nói rõ màn hình bạn đang gặp.</p>"),
    ]),
"en": dict(
    title="TCD CAD installation guide – step by step with pictures",
    desc="How to install TCD CAD on Windows step by step with pictures, and what to do when Windows shows the blue “Windows protected your PC” warning.",
    h1="Installation guide", lead="Step by step with pictures, and what to do if Windows shows a warning.",
    secs=[
        ("Before you install", "<p>Download TCD CAD in the <a href=\"/en/#download\">Download</a> section on the home page. We recommend checking the SHA-256 hash of the download as described in the <a href=\"/en/guide.html\">Guide</a> before installing. Your screens may differ slightly from the pictures.</p>"),
        ("If Chrome blocks the download", "<p>The installer is new, has few downloads and is not yet signed, so Chrome may treat it as a suspicious (uncommon or unfamiliar) file and block it instead of saving it, with the message <strong>Suspicious download blocked</strong>. Continue only if you downloaded the installer from tcdcad.com:</p>"
            + ol(["Press <strong>Ctrl+J</strong> to open Chrome’s list of downloads.",
                  "On the TCD CAD file line, choose <strong>Download suspicious file</strong>.",
                  "Check the file’s SHA-256 hash as described in the <a href=\"/en/guide.html\">Guide</a>. If it matches, unzip and install; if not, delete the file and download it again."])
            + "<p>You do not need to turn off any Chrome protection.</p>"),
        ("Unzip the download", "<p>The download is a compressed file <span class=\"code\">TCD_CAD_Setup_…zip</span>. It contains the installer and an <strong>Installation guide</strong> shortcut (named “Hướng dẫn cài đặt”) that opens this page.</p>"
            + ol(["Right-click the downloaded <span class=\"code\">TCD_CAD_Setup_…zip</span>, choose <strong>Extract All</strong>, then click <strong>Extract</strong>.",
                  "The extracted folder opens with two files: the installer <span class=\"code\">TCD_CAD_Setup_…exe</span> and the guide shortcut.",
                  "Double-click the installer to install. Windows may show a warning: see the sections below."])),
        ("If Windows shows the blue “Windows protected your PC” box", "<p>The beta installer is not yet signed with a publisher certificate, so the first time you run it Windows may show a blue warning with “Unknown publisher”. Windows does this for any software that is unsigned or still has few users; it does not mean the file is damaged. Continue only if you downloaded the installer from tcdcad.com and the SHA-256 hash matches.</p>"
            + ol(["On the blue box there is <strong>no</strong> run button yet. Click <strong>More info</strong> at the left, where the yellow arrow points.", "A new button appears. Click <strong>Run anyway</strong> at the bottom right.", "The installer opens. Continue with the steps below."])
            + fig(6, 557, 532, "Blue Windows protected your PC box with an arrow pointing at More info") + fig(7, 1000, 836, "After clicking More info, click Run anyway")
            + "<p>If the two SHA-256 hashes differ, do not click Run anyway: delete the file and download it again. You do not need to turn off any Windows protection. If the PC is managed by your organization and there is no Run anyway button, ask the person who looks after the PC.</p>"),
        ("If nothing happens when you open the installer", "<p>Because the installer is not yet signed, Windows or your antivirus may hold the file back to check it, or block it without a message. Try these in order:</p>"
            + ol(["Wait about one minute and do not click again and again. Check whether the installer appears on the taskbar.",
                  "Open <strong>Windows Security</strong> → <strong>Virus &amp; threat protection</strong> → <strong>Protection history</strong>. If the TCD CAD installer was blocked or quarantined, check the SHA-256 hash first; only if it matches, choose Allow or Restore.",
                  "If you use another antivirus, open it and look at its quarantine.",
                  "Open <strong>Task Manager</strong> (press Ctrl+Shift+Esc). If the TCD CAD installer is running without a window, select it, click <strong>End task</strong>, then run the installer again."])
            + "<p>You do not need to turn off any protection. If it still does not work, send a message in the <a href=\"/en/#contact\">Contact</a> section with a screenshot of Protection history.</p>"),
        ("Step 1. Accept the agreement", "<p>Read the Terms of Use, choose <strong>I accept the agreement</strong> and click <strong>Next</strong>.</p>" + fig(1, 604, 469, "Installer license screen with I accept the agreement selected")),
        ("Step 2. Read the beta notice", "<p>This is a free beta for individuals, paid work included. Read the note about saving DWG files: back up the original before opening, use “Save As” to write a new file, and check the file before sending it on or building from it. Click <strong>Next</strong>.</p>" + fig(2, 593, 460, "Beta information screen")),
        ("Step 3. Choose additional tasks", "<p>The box <strong>Use TCD CAD as the default app for .dwg and .dxf files</strong> is ticked by default. Untick it to keep your current app. Click <strong>Next</strong>.</p>" + fig(3, 591, 458, "Additional tasks screen")),
        ("Step 4. Install", "<p>Check your choices and click <strong>Install</strong>. It usually finishes in a few minutes.</p>" + fig(4, 594, 458, "Ready to install screen")),
        ("Step 5. Finish", "<p>Keep <strong>Open TCD CAD</strong> ticked and click <strong>Finish</strong> to start the software. If Windows keeps your old app instead of TCD CAD, tick the second box to open the Windows default-apps page.</p>" + fig(5, 590, 460, "Setup complete screen")),
        ("Need help?", "<p>See the <a href=\"/en/guide.html\">Guide</a> or send a message in the <a href=\"/en/#contact\">Contact</a> section and tell us which screen you are on.</p>"),
    ]),
}


def install_page(lang):
    a = I[lang]
    secs = "".join(f"<h2>{h}</h2>\n{b}\n" for h, b in a["secs"])
    body = f"""<div class="page-head"><div class="wrap"><h1>{a['h1']}</h1><p class="muted">{a['lead']}</p></div></div>
<div class="wrap"><div class="prose">
{secs}</div></div>"""
    return shell(lang, "install.html", a["title"], a["desc"], body)
