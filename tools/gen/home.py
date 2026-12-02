from common import *
from tools import tool_index


def form(lang, goi, fid):
    if lang == "vi":
        label, cons, btn = "Email của bạn", 'Tôi đồng ý nhận thông báo và đã đọc <a href="/privacy.html">Chính sách quyền riêng tư</a>.', "Báo tôi khi có bản tải"
    else:
        label, cons, btn = "Your email", 'I agree to receive notifications and have read the <a href="/en/privacy.html">Privacy Policy</a>.', "Notify me when available"
    return f"""<form class="waitlist" data-waitlist data-goi="{goi}" novalidate>
  <label class="lbl" for="{fid}">{label}</label>
  <input type="email" id="{fid}" name="email" autocomplete="email" inputmode="email" required maxlength="254" placeholder="ten@congty.vn">
  <div class="hp" aria-hidden="true"><label>Website <input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
  <label class="check"><input type="checkbox" name="consent" required><span>{cons}</span></label>
  <div class="ts" data-turnstile></div>
  <button class="btn btn-block" type="submit">{btn}</button>
  <p class="form-msg" role="status" aria-live="polite"></p>
</form>"""


def feedback_form(lang):
    if lang == "vi":
        L = dict(loai="Loại phản hồi", opts=[("gop_y", "Góp ý"), ("bao_loi", "Báo lỗi"), ("du_lieu", "Yêu cầu về dữ liệu cá nhân")], nd="Nội dung",
                 ph="Bạn đang làm gì, gặp điều gì, mong muốn gì…", em="Email (không bắt buộc, để chúng tôi trả lời)",
                 cons='Tôi đồng ý để lưu nội dung này nhằm xử lý phản hồi và đã đọc <a href="/privacy.html">Chính sách quyền riêng tư</a>.', btn="Gửi phản hồi")
    else:
        L = dict(loai="Type", opts=[("gop_y", "Feedback"), ("bao_loi", "Bug report"), ("du_lieu", "Personal data request")], nd="Message",
                 ph="What you were doing, what happened, what you would like…", em="Email (optional, so we can reply)",
                 cons='I agree to this message being stored to handle my feedback and have read the <a href="/en/privacy.html">Privacy Policy</a>.', btn="Send feedback")
    opts = "".join(f'<option value="{v}">{t}</option>' for v, t in L["opts"])
    return f"""<form class="waitlist fb" data-feedback novalidate>
  <label class="lbl" for="fb-loai">{L['loai']}</label>
  <select id="fb-loai" name="loai">{opts}</select>
  <label class="lbl" for="fb-nd">{L['nd']}</label>
  <textarea id="fb-nd" name="noi_dung" rows="5" required maxlength="2000" placeholder="{esc(L['ph'])}"></textarea>
  <label class="lbl" for="fb-em">{L['em']}</label>
  <input type="email" id="fb-em" name="email" autocomplete="email" inputmode="email" maxlength="254">
  <div class="hp" aria-hidden="true"><label>Website <input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
  <label class="check"><input type="checkbox" name="consent" required><span>{L['cons']}</span></label>
  <div class="ts" data-turnstile></div>
  <button class="btn btn-block" type="submit">{L['btn']}</button>
  <p class="form-msg" role="status" aria-live="polite"></p>
</form>"""


T = {
"vi": dict(
    title="TCD CAD – Phần mềm vẽ 2D mở và lưu tệp .dwg, .dxf",
    desc="TCD CAD: phần mềm vẽ 2D mở và lưu tệp .dwg, .dxf. Khởi động nhanh, mở bản vẽ nặng mượt, bộ cài nhẹ, có công cụ riêng cho nghề xây dựng Việt Nam.",
    eyebrow="Phần mềm vẽ 2D · Bản miễn phí",
    h1="TCD CAD – phần mềm vẽ 2D cho người làm bản vẽ",
    lead="Mở và lưu tệp <strong>.dwg</strong>, <strong>.dxf</strong>. Khởi động nhanh, mở bản vẽ nặng mượt, bộ cài nhẹ (dưới 100 MB), lệnh quen thuộc với người dùng CAD, cùng công cụ riêng cho nghề xây dựng Việt Nam.",
    cta2="Xem tính năng", meta="Dành cho Windows · Có bản miễn phí",
    art_alt="Hình minh hoạ một bản vẽ mặt bằng 2D",
    why_h="Vì sao có TCD CAD",
    why_lead="Phần lớn thời gian, người làm bản vẽ chỉ cần một số việc cơ bản làm cho thật tốt.",
    why=[
        ("◔", "Dùng không nhiều, sao phải trả nhiều", "Nhiều người chỉ cần mở, vẽ, sửa và in bản vẽ 2D mỗi ngày, nhưng phải bỏ nhiều tiền cho cả bộ tính năng đồ sộ mà không bao giờ dùng hết. TCD CAD tập trung vào đúng những việc đó: gọn, nhanh, có bản miễn phí để bắt đầu."),
        ("✔", "Miễn phí cũng phải ổn định", "Phần mềm vẽ là công cụ làm việc hằng ngày; treo máy hay mất tệp là mất giờ công. TCD CAD có kiểm thử tự động, nhật ký cập nhật công khai có ngày, và đội ngũ công ty đứng sau hỗ trợ trực tiếp."),
        ("AI", "Trợ lý AI tiết kiệm thời gian", "Hỏi bằng tiếng Việt và nhờ làm những việc lặp lại ngay trong phần mềm, bớt thao tác tay."),
    ],
    who_h="Dành cho ai", who_lead="Bất kỳ ai làm việc hằng ngày với bản vẽ 2D.",
    who=[
        ("▦", "Kiến trúc sư, thiết kế", "Vẽ và chỉnh mặt bằng, mặt đứng, mặt cắt; in ra nhiều tờ theo đúng khung tên."),
        ("✚", "Kỹ sư kết cấu, cơ điện", "Mở bản vẽ do bên khác gửi, xem, chỉnh sửa và lưu lại thành tệp .dwg, .dxf."),
        ("▣", "Thiết kế nội thất", "Làm việc nhanh trên bản vẽ nhiều lớp, nhiều block, rồi xuất PDF gửi khách."),
        ("Σ", "Nhà thầu, đội thi công", "Mở bản vẽ nhận từ thiết kế, xem, chỉnh nhanh và in ra nhiều tờ cho công trường."),
    ],
    steps_h="Bắt đầu trong 3 bước",
    steps=[
        ("1", "Tải bộ cài", "Bấm “Tải bản miễn phí” ở mục Tải về. Kiểm tra mã SHA-256 nếu muốn chắc tệp nguyên vẹn."),
        ("2", "Cài đặt", "Chạy bộ cài (dưới 100 MB) và làm theo các bước trên màn hình."),
        ("3", "Mở bản vẽ", "Mở tệp .dwg hoặc .dxf của bạn, chỉnh sửa và lưu lại. Gõ lệnh theo thói quen của người dùng CAD."),
    ],
    f_h="Tính năng", f_lead="Những điều bạn dùng hằng ngày, làm gọn và nhanh.",
    f_core="Nền tảng vẽ",
    core=[
        ("DWG", "Mở và lưu .dwg, .dxf", "Làm việc trực tiếp với tệp bản vẽ bạn đang có, không cần chuyển đổi trung gian."),
        ("⚡", "Khởi động nhanh", "Mở phần mềm và bắt đầu vẽ ngay, không phải chờ lâu."),
        ("▤", "Bản vẽ nặng vẫn mượt", "Phóng to, thu nhỏ, kéo bản vẽ lớn mượt tay."),
        ("↓", "Bộ cài nhẹ", "Bộ cài dưới 100 MB, tải và cài nhanh trên máy văn phòng."),
        ("⌨", "Lệnh quen thuộc", "Gõ lệnh theo thói quen của người dùng CAD, ít phải học lại."),
        ("VI", "Giao diện tiếng Việt", "Giao diện và hướng dẫn bằng tiếng Việt, phù hợp người làm bản vẽ trong nước."),
    ],
    f_vn="Công cụ riêng cho nghề xây dựng Việt Nam",
    f_vn_lead="Những việc lặp lại mỗi ngày ở văn phòng thiết kế và công trường, gom thành công cụ làm một lần là xong.",
    vn=[
        ("🖨", "In hàng loạt theo khung tên", "Bản vẽ có nhiều khung tên? Gõ lệnh INKHUNG để in hoặc xuất PDF cả loạt một lần, một tệp cho cả bộ hoặc mỗi tờ một tệp."),
        ("Aa", "Chuyển mã chữ TCVN3/VNI sang Unicode", "Bản vẽ cũ hiện chữ tiếng Việt thành ký tự lạ? Chuyển sang Unicode để đọc, tìm kiếm và in đúng."),
        ("AI", "Trợ lý AI tiết kiệm thời gian", "Hỏi bằng tiếng Việt và nhờ làm những việc lặp lại ngay trong phần mềm, bớt thao tác tay. Không bị khoá tính năng: bạn nhập khoá API Claude của chính mình và dùng theo nhu cầu."),
    ],
    priv_h="Bản vẽ của bạn ở trên máy của bạn",
    priv_t="Bản vẽ được xử lý ngay trên máy tính của bạn. Chúng tôi không tải bản vẽ lên máy chủ. Chỉ khi chính bạn bấm gửi góp ý hoặc báo lỗi thì mới có dữ liệu được gửi đi, và chỉ để sửa lỗi. Website không dùng cookie theo dõi. Chi tiết trong <a href=\"/privacy.html\">Chính sách quyền riêng tư</a>.",
    d_h="Xem phần mềm làm việc", d_lead="Video và ảnh chụp màn hình thật sẽ được cập nhật tại đây.",
    d_video="[Chỗ đặt video demo]", d_video_cap="Video giới thiệu TCD CAD (sẽ cập nhật).",
    d_shot="[Chỗ đặt ảnh chụp phần mềm]", d_shot_cap="Ảnh chụp màn hình (sẽ cập nhật).",
    dl_h="Tải TCD CAD", dl_lead="Bản miễn phí cho Windows. Kiểm tra mã SHA-256 để chắc tệp tải về nguyên vẹn.",
    dl_btn="Tải bản miễn phí", dl_ver="Phiên bản", dl_date="Ngày phát hành", dl_size="Dung lượng", dl_sha="Mã SHA-256",
    dl_how="Cách kiểm tra mã trên Windows: mở PowerShell và gõ <span class=\"code\">Get-FileHash tên-tệp.exe</span>, rồi so với mã ở trên. Hai mã phải giống hệt nhau. Xem thêm ở <a href=\"/guide.html\">Hướng dẫn</a>.",
    dl_terms="Khi tải và dùng, bạn đồng ý với <a href=\"/terms.html\">Điều khoản sử dụng</a>.",
    dl_soon_h="Chưa có bản tải", dl_soon_t="Bộ cài đang được chuẩn bị. Để lại email, chúng tôi sẽ báo khi có bản tải.",
    faq_h="Hỏi đáp",
    faq=[
        ("TCD CAD là gì?", "<p>TCD CAD là phần mềm vẽ 2D của Công ty Tân Cổ Điển (NEW ROMA), mở và lưu tệp .dwg, .dxf, có thêm công cụ cho công việc bản vẽ xây dựng tại Việt Nam.</p>"),
        ("TCD CAD mở và lưu được những phiên bản tệp nào?", "<p>Mở DWG các đời từ R14 đến 2018, mở và lưu DXF, xuất PDF. Xem bảng chi tiết ở trang <a href=\"/guide.html\">Hướng dẫn</a>.</p>"),
        ("TCD CAD chạy trên hệ điều hành nào?", "<p>Hiện có bản cho Windows.</p>"),
        ("Bản miễn phí có tốn tiền không?", '<p>Không. Bản miễn phí tải và dùng không cần thanh toán. Quy định của bản miễn phí nằm trong <a href="/terms.html">Điều khoản sử dụng</a> và có thể thay đổi, chúng tôi sẽ báo trước.</p>'),
        ("Bản vẽ của tôi có bị tải lên máy chủ không?", '<p>Không. Bản vẽ được xử lý ngay trên máy của bạn. Chỉ khi bạn tự bấm gửi góp ý/báo lỗi thì mới có dữ liệu được gửi đi. Chi tiết ở <a href="/privacy.html">Quyền riêng tư</a>.</p>'),
        ("Trợ lý AI có bắt buộc không, có tốn phí không?", "<p>Không bắt buộc. Trợ lý không bị khoá tính năng; bạn nhập khoá API Claude của chính mình và dùng theo nhu cầu. Chi phí dùng khoá do nhà cung cấp AI tính theo tài khoản của bạn. Nội dung bạn hỏi được gửi từ máy bạn tới nhà cung cấp AI, không qua máy chủ của chúng tôi.</p>"),
        ("Tôi có cần mã kích hoạt (key) không?", "<p>Không cần để bắt đầu; tải về là dùng được ngay. Bản miễn phí có giới hạn in/xuất PDF; khi đạt giới hạn, phần mềm sẽ hỏi mã kích hoạt để tiếp tục. Chi tiết trong <a href=\"/terms.html\">Điều khoản sử dụng</a>.</p>"),
        ("Tôi có thể tin hoàn toàn vào kết quả phần mềm tạo ra không?", "<p>TCD CAD là công cụ hỗ trợ. Người hành nghề cần tự kiểm tra bản vẽ, kích thước, kết cấu và khối lượng trước khi thi công.</p>"),
        ("Làm sao biết tệp tải về đúng bản gốc?", '<p>So mã SHA-256 hiển thị ở mục Tải về với mã của tệp bạn đã tải. Xem cách làm ở <a href="/guide.html">Hướng dẫn</a>.</p>'),
        ("Tôi xem phiên bản mới và thay đổi ở đâu?", '<p>Phiên bản mới và nội dung thay đổi được đăng ở <a href="/changelog.html">Nhật ký cập nhật</a>, kèm ngày phát hành.</p>'),
        ("Gặp lỗi hoặc muốn góp ý thì làm thế nào?", "<p>Liên hệ qua email hoặc Zalo ở mục Liên hệ. Mô tả việc bạn đang làm và lỗi gặp phải. Chỉ gửi bản vẽ khi bạn muốn và đồng ý.</p>"),
        ("TCD CAD có liên quan tới Autodesk không?", "<p>Không. AutoCAD và DWG là nhãn hiệu của Autodesk, Inc.</p>"),
    ],
    c_h="Góp ý và liên hệ", c_lead="Phần mềm đang ở giai đoạn thử nghiệm, phản hồi của bạn rất quan trọng. Gửi góp ý hoặc báo lỗi cho chúng tôi:",
),
"en": dict(
    title="TCD CAD – 2D drafting software that opens and saves .dwg and .dxf files",
    desc="TCD CAD: 2D drafting software that opens and saves .dwg and .dxf files. Fast start-up, smooth with heavy drawings, small installer, with tools for Vietnamese construction work.",
    eyebrow="2D drafting software · Free edition",
    h1="TCD CAD – 2D drafting software for drawing professionals",
    lead="Open and save <strong>.dwg</strong> and <strong>.dxf</strong> files. Fast start-up, smooth with heavy drawings, a small installer (under 100 MB), familiar commands for CAD users, plus tools made for Vietnamese construction work.",
    cta2="See features", meta="For Windows · Free edition available",
    art_alt="Illustration of a 2D floor plan drawing",
    why_h="Why TCD CAD",
    why_lead="Most of the time, drawing professionals need a handful of basic jobs done really well.",
    why=[
        ("◔", "You use little, so why pay a lot", "Many people only need to open, draw, edit and print 2D drawings every day, yet pay a lot for a huge feature set they never fully use. TCD CAD focuses on exactly those jobs: lean, fast, with a free edition to start."),
        ("✔", "Free should still be stable", "Drawing software is a daily work tool; a freeze or lost file costs working hours. TCD CAD has automated testing, a public dated changelog, and a company behind it offering direct support."),
        ("AI", "An AI assistant that saves time", "Ask in plain language and hand off repetitive tasks inside the software, with fewer manual steps."),
    ],
    who_h="Who it is for", who_lead="Anyone who works with 2D drawings every day.",
    who=[
        ("▦", "Architects and designers", "Draw and edit plans, elevations and sections; print many sheets with the right title blocks."),
        ("✚", "Structural and MEP engineers", "Open drawings sent by others, review, edit and save them as .dwg or .dxf files."),
        ("▣", "Interior designers", "Work quickly on drawings with many layers and blocks, then export PDFs for clients."),
        ("Σ", "Contractors and site teams", "Open drawings received from designers, review, adjust quickly and print many sheets for the site."),
    ],
    steps_h="Get started in 3 steps",
    steps=[
        ("1", "Download the installer", "Press “Download free version” in the Download section. Check the SHA-256 hash if you want to confirm the file is intact."),
        ("2", "Install", "Run the installer (under 100 MB) and follow the on-screen steps."),
        ("3", "Open a drawing", "Open your .dwg or .dxf file, edit and save. Type commands the way CAD users are used to."),
    ],
    f_h="Features", f_lead="What you use every day, made lean and fast.",
    f_core="Drafting core",
    core=[
        ("DWG", "Open and save .dwg, .dxf", "Work directly with the drawing files you already have, with no intermediate conversion."),
        ("⚡", "Fast start-up", "Launch and start drawing without a long wait."),
        ("▤", "Heavy drawings stay smooth", "Zoom and pan large drawings comfortably."),
        ("↓", "Small installer", "Under 100 MB, quick to download and install on office PCs."),
        ("⌨", "Familiar commands", "Type commands the way CAD users are used to; less relearning."),
        ("VI", "Vietnamese interface", "Interface and guides in Vietnamese, made for drafting work in Vietnam."),
    ],
    f_vn="Tools for Vietnamese construction work",
    f_vn_lead="Tasks repeated every day in design offices and on site, packaged so you do them once.",
    vn=[
        ("🖨", "Batch printing by title block", "A drawing with many title blocks? Type INKHUNG to print or export PDF in one go: one file for the whole set or one per sheet."),
        ("Aa", "TCVN3/VNI to Unicode text conversion", "Old drawings showing strange characters instead of Vietnamese text? Convert to Unicode to read, search and print correctly."),
        ("AI", "AI assistant that saves time", "Ask in plain language and hand off repetitive tasks inside the software, with fewer manual steps. Not feature-locked: enter your own Claude API key and use it as much as you need."),
    ],
    priv_h="Your drawings stay on your computer",
    priv_t="Drawings are processed on your own computer. We do not upload drawings to a server. Data is sent only if you press the feedback or bug-report button yourself, and only to fix bugs. This website uses no tracking cookies. Details in the <a href=\"/en/privacy.html\">Privacy Policy</a>.",
    d_h="See it at work", d_lead="Real video and screenshots will be added here.",
    d_video="[Demo video placeholder]", d_video_cap="TCD CAD intro video (coming).",
    d_shot="[Screenshot placeholder]", d_shot_cap="Screenshot (coming).",
    dl_h="Download TCD CAD", dl_lead="Free edition for Windows. Check the SHA-256 hash to make sure the file arrived intact.",
    dl_btn="Download free version", dl_ver="Version", dl_date="Release date", dl_size="Size", dl_sha="SHA-256",
    dl_how="To check on Windows: open PowerShell and type <span class=\"code\">Get-FileHash file-name.exe</span>, then compare with the hash above. They must be identical. More in the <a href=\"/en/guide.html\">Guide</a>.",
    dl_terms="By downloading and using it you agree to the <a href=\"/en/terms.html\">Terms of Use</a>.",
    dl_soon_h="Download not available yet", dl_soon_t="The installer is being prepared. Leave your email and we will tell you when it is ready.",
    faq_h="FAQ",
    faq=[
        ("What is TCD CAD?", "<p>TCD CAD is 2D drafting software from Tan Co Dien Company (NEW ROMA). It opens and saves .dwg and .dxf files and adds tools for construction drawing work in Vietnam.</p>"),
        ("Which file versions can TCD CAD open and save?", "<p>It opens DWG generations R14 to 2018, opens and saves DXF, and exports PDF. See the detailed table in the <a href=\"/en/guide.html\">Guide</a>.</p>"),
        ("Which operating system does it run on?", "<p>There is a Windows version.</p>"),
        ("Does the free edition cost anything?", '<p>No. The free edition can be downloaded and used without payment. Its rules are in the <a href="/en/terms.html">Terms of Use</a> and may change with advance notice.</p>'),
        ("Are my drawings uploaded to a server?", '<p>No. Drawings are processed on your own computer. Data is sent only if you press the feedback/bug-report button yourself. See <a href="/en/privacy.html">Privacy</a>.</p>'),
        ("Is the AI assistant required, and does it cost anything?", "<p>It is not required. The assistant is not feature-locked; you enter your own Claude API key and use it as needed. The cost of using the key is charged by the AI provider to your own account. What you ask goes from your computer to the AI provider, not through our servers.</p>"),
        ("Do I need an activation code (key)?", "<p>Not to get started; download and use it right away. The free edition has a print/PDF export limit; when you reach it, the software asks for an activation code to continue. Details in the <a href=\"/en/terms.html\">Terms of Use</a>.</p>"),
        ("Can I fully rely on the results the software produces?", "<p>TCD CAD is a support tool. Professionals must check drawings, dimensions, structure and quantities themselves before construction.</p>"),
        ("How do I know the download is genuine?", '<p>Compare the SHA-256 hash shown in the Download section with the hash of the file you downloaded. See the <a href="/en/guide.html">Guide</a>.</p>'),
        ("Where do I see new versions and changes?", '<p>New versions and their changes are posted in the <a href="/en/changelog.html">Changelog</a> with release dates.</p>'),
        ("What if I hit a bug or want to give feedback?", "<p>Contact us by email or Zalo in the Contact section. Describe what you were doing and the problem. Send a drawing only if you want to and agree.</p>"),
        ("Is TCD CAD affiliated with Autodesk?", "<p>No. AutoCAD and DWG are trademarks of Autodesk, Inc.</p>"),
    ],
    c_h="Feedback and contact", c_lead="The software is in a testing phase and your feedback matters. Send us feedback or a bug report:",
),
}


def card(ic, t, d):
    return f'<div class="card"><div class="ico" aria-hidden="true">{ic}</div><h3>{t}</h3><p>{d}</p></div>'


def home(lang):
    t = T[lang]
    core = "".join(card(*c) for c in t["core"])
    vn = "".join(card(*c) for c in t["vn"])
    who = "".join(card(*c) for c in t["who"])
    why = "".join(card(*c) for c in t["why"])
    steps = "".join(f'<li class="step"><span class="num" aria-hidden="true">{n}</span><div><h3>{h}</h3><p>{d}</p></div></li>' for n, h, d in t["steps"])
    faq = "".join(f"<details><summary>{q}</summary><div class=\"ans\">{a}</div></details>" for q, a in t["faq"])
    body = f"""<section class="hero">
  <div class="wrap">
    <div>
      <span class="eyebrow">{t['eyebrow']}</span>
      <h1>{t['h1']}</h1>
      <p class="lead">{t['lead']}</p>
      <div class="hero-actions">
        <a class="btn btn-accent" href="#download" data-download>{t['dl_btn']}</a>
        <a class="btn btn-ghost" href="#features">{t['cta2']}</a>
      </div>
      <p class="hero-meta">{t['meta']}</p>
    </div>
    <div class="hero-art"><img src="/assets/img/hero.svg" width="640" height="440" alt="{esc(t['art_alt'])}" fetchpriority="high"></div>
  </div>
</section>

<section id="why">
  <div class="wrap">
    <div class="section-head"><h2>{t['why_h']}</h2><p class="lead">{t['why_lead']}</p></div>
    <div class="grid c3">{why}</div>
  </div>
</section>

<section id="who" class="alt">
  <div class="wrap">
    <div class="section-head"><h2>{t['who_h']}</h2><p class="lead">{t['who_lead']}</p></div>
    <div class="grid c4">{who}</div>
  </div>
</section>

<section id="steps">
  <div class="wrap">
    <div class="section-head"><h2>{t['steps_h']}</h2></div>
    <ol class="steps">{steps}</ol>
  </div>
</section>

<section id="features">
  <div class="wrap">
    <div class="section-head"><h2>{t['f_h']}</h2><p class="lead">{t['f_lead']}</p></div>
    <h3 class="sub">{t['f_core']}</h3>
    <div class="grid c3">{core}</div>
    <h3 class="sub">{t['f_vn']}</h3>
    <p class="muted narrow">{t['f_vn_lead']}</p>
    <div class="grid c3">{vn}</div>
  </div>
</section>

<section id="privacy-note" class="alt">
  <div class="wrap">
    <div class="section-head"><h2>{t['priv_h']}</h2><p class="lead">{t['priv_t']}</p></div>
  </div>
</section>

<section id="demo">
  <div class="wrap">
    <div class="section-head"><h2>{t['d_h']}</h2><p class="lead">{t['d_lead']}</p></div>
    <div class="grid c2">
      <figure><div class="ph video" role="img" aria-label="{esc(t['d_video'])}">{t['d_video']}</div><figcaption>{t['d_video_cap']}</figcaption></figure>
      <figure><div class="ph shot" role="img" aria-label="{esc(t['d_shot'])}">{t['d_shot']}</div><figcaption>{t['d_shot_cap']}</figcaption></figure>
    </div>
  </div>
</section>

<section id="download" class="alt">
  <div class="wrap">
    <div class="section-head"><h2>{t['dl_h']}</h2><p class="lead">{t['dl_lead']}</p></div>
    <div class="dl">
      <div class="card">
        <ul class="facts">
          <li><span class="k">{t['dl_ver']}</span><strong data-v="version">—</strong></li>
          <li><span class="k">{t['dl_date']}</span><strong data-v="date">—</strong></li>
          <li><span class="k">{t['dl_size']}</span><strong data-v="size">—</strong></li>
        </ul>
        <p><span class="k muted small">{t['dl_sha']}</span><span class="hash" data-v="sha256">—</span></p>
        <p class="small muted">{t['dl_how']}</p>
        <a class="btn btn-block" href="#download" data-download>{t['dl_btn']}</a>
        <p class="small muted center">{t['dl_terms']}</p>
      </div>
      <div class="card" data-when="no-download">
        <h3>{t['dl_soon_h']}</h3>
        <p>{t['dl_soon_t']}</p>
        {form(lang, 'free', 'wl-free')}
      </div>
    </div>
  </div>
</section>

<section id="faq">
  <div class="wrap">
    <div class="section-head"><h2>{t['faq_h']}</h2></div>
    <div class="narrow">{faq}</div>
  </div>
</section>

<section id="contact" class="alt">
  <div class="wrap">
    <div class="section-head"><h2>{t['c_h']}</h2><p class="lead">{t['c_lead']}</p></div>
    <div class="narrow-sm">{feedback_form(lang)}</div>
    <ul class="facts narrow-sm">
      <li data-needs="contact.email" hidden><span class="k">Email</span><a data-cfg-href="contact.email" data-cfg-kind="mail"></a></li>
      <li data-needs="contact.zalo" hidden><span class="k">Zalo</span><a data-cfg-href="contact.zalo" data-cfg-kind="zalo"></a></li>
    </ul>
  </div>
</section>"""
    return shell(lang, "", t["title"], t["desc"], body)


# ------------------------------------------------------------------ HƯỚNG DẪN
G = {
"vi": dict(
    title="Hướng dẫn tải, cài đặt và kiểm tra tệp – TCD CAD",
    desc="Hướng dẫn tải TCD CAD, kiểm tra mã SHA-256, cài đặt, gỡ cài đặt và cách liên hệ hỗ trợ.",
    h1="Hướng dẫn", lead="Từ tải bộ cài đến lúc mở bản vẽ đầu tiên.",
    secs=[
        ("1. Tải bộ cài", "<p>Vào mục <a href=\"/#download\">Tải về</a> trên trang chủ và bấm “Tải bản miễn phí”. Nếu nút ghi “Sắp có” nghĩa là bộ cài chưa phát hành; hãy để lại email ở cùng mục để được báo.</p>"),
        ("2. Kiểm tra tệp tải về (nên làm)", "<p>Mỗi phiên bản có một mã SHA-256 ghi ở mục Tải về. Mã này giống như dấu vân tay của tệp: nếu tệp bị lỗi khi tải hoặc bị thay đổi, mã sẽ khác.</p><ol><li>Mở thư mục chứa tệp vừa tải, bấm chuột phải vào khoảng trống trong khi giữ phím Shift, chọn “Open PowerShell window here” (hoặc mở PowerShell rồi chuyển tới thư mục đó).</li><li>Gõ: <span class=\"code\">Get-FileHash tên-tệp.exe -Algorithm SHA256</span> rồi Enter.</li><li>So dãy ký tự hiện ra với mã trên website. Hai dãy phải giống hệt nhau.</li></ol><p>Nếu hai mã khác nhau, hãy xoá tệp, tải lại từ trang này. Nếu vẫn khác, đừng cài và liên hệ chúng tôi.</p>"),
        ("3. Cài đặt", "<p>Chạy bộ cài và làm theo các bước trên màn hình. Bộ cài nhẹ (dưới 100 MB) nên thường hoàn tất nhanh.</p><p>Bộ cài hiện chưa có chữ ký số của nhà phát hành, nên Windows có thể hiện hộp xanh “Windows protected your PC”. Khi đó:</p><ol><li>Chắc chắn bạn đã tải bộ cài từ tcdcad.com và làm bước 2.</li><li>Hai mã khác nhau: đừng chạy, hãy xoá tệp.</li><li>Hai mã giống hệt nhau: bấm “Thông tin thêm” (More info), rồi “Vẫn chạy” (Run anyway).</li></ol><p>Không cần tắt tính năng bảo vệ nào của Windows. Nếu máy do cơ quan quản lý, hãy hỏi người phụ trách máy trước.</p>"),
        ("4. Mở bản vẽ đầu tiên", "<p>Mở TCD CAD, chọn mở tệp .dwg hoặc .dxf. Nên thử trên một <strong>bản sao</strong> của bản vẽ thật trong lần đầu; luôn giữ bản gốc.</p>"),
        ("Định dạng hỗ trợ", "<p>Dựa trên kiểm tra nội bộ với các bản vẽ mẫu.</p><div class=\"tablewrap\"><table><thead><tr><th>Hạng mục</th><th>Hỗ trợ</th></tr></thead><tbody><tr><td>Mở DWG</td><td>Các đời R14, 2000, 2004, 2007, 2010, 2013 và 2018 (đời 2018 dùng chung cho các phiên bản CAD từ 2018 trở đi).</td></tr><tr><td>Mở DXF</td><td>DXF 2000 và 2018. DXF đời R12 mở được, với giới hạn của chính định dạng R12.</td></tr><tr><td>Lưu DWG</td><td>Bản vẽ gốc từ đời 2007 trở lên được lưu giữ nguyên đời. Bản vẽ gốc đời R14, 2000 hoặc 2004 được lưu ở đời 2004.</td></tr><tr><td>Lưu DXF</td><td>Có.</td></tr><tr><td>Xuất PDF</td><td>Có, nét vector.</td></tr><tr><td>Chưa hỗ trợ</td><td>Đối tượng 3D (khối, mặt), tạo block động mới, nhập PDF thành nét vẽ.</td></tr></tbody></table></div><p class=\"small muted\">Tệp phức tạp có thể có đối tượng chưa hiển thị đầy đủ. Hãy thử trên một bản sao và luôn giữ bản gốc.</p>"),
        ("5. Dùng thử công cụ riêng", "<p>Phần mềm có các công cụ cho nghề xây dựng: in hàng loạt theo khung tên, chuyển mã chữ TCVN3/VNI sang Unicode. Hướng dẫn riêng từng công cụ ở danh sách bên dưới. Kết quả do phần mềm tạo ra chỉ để tham khảo; hãy kiểm tra lại trước khi thi công.</p>"),
        ("Dùng Trợ lý AI", "<p>Trợ lý AI không bị khoá tính năng nhưng cần khoá API của nhà cung cấp AI (Claude). Bạn tự tạo khoá ở tài khoản của mình, nhập vào phần cài đặt của trợ lý trong phần mềm và tự chịu chi phí theo nhà cung cấp. Không chia sẻ khoá cho người khác. Nội dung bạn hỏi được gửi từ máy bạn tới nhà cung cấp AI.</p>"),
        ("6. Gỡ cài đặt", "<p>Vào Cài đặt của Windows, mục Ứng dụng, chọn TCD CAD và gỡ cài đặt. Bản vẽ của bạn là các tệp riêng trên máy và không bị xoá.</p>"),
        ("7. Gặp lỗi hoặc cần hỗ trợ", "<p>Liên hệ qua email hoặc Zalo ở mục <a href=\"/#contact\">Liên hệ</a>. Cho chúng tôi biết phiên bản (ghi trong phần mềm), việc bạn đang làm và lỗi gặp phải. Chỉ gửi bản vẽ khi bạn muốn; trước khi gửi, hãy đọc <a href=\"/privacy.html\">Chính sách quyền riêng tư</a>.</p>"),
    ],
),
"en": dict(
    title="Guide: download, install and verify – TCD CAD",
    desc="How to download TCD CAD, verify the SHA-256 hash, install, uninstall and get support.",
    h1="Guide", lead="From downloading the installer to opening your first drawing.",
    secs=[
        ("1. Download the installer", "<p>Go to the <a href=\"/en/#download\">Download</a> section on the home page and press “Download free version”. If the button says “Coming soon” the installer is not released yet; leave your email in the same section to be notified.</p>"),
        ("2. Verify the file (recommended)", "<p>Each version has a SHA-256 hash shown in the Download section. It works like a fingerprint of the file: if the file is damaged in transit or altered, the hash changes.</p><ol><li>Open the folder with the downloaded file, Shift + right-click in empty space and choose “Open PowerShell window here” (or open PowerShell and go to that folder).</li><li>Type: <span class=\"code\">Get-FileHash file-name.exe -Algorithm SHA256</span> and press Enter.</li><li>Compare the string shown with the hash on the website. They must be identical.</li></ol><p>If they differ, delete the file and download again from this site. If they still differ, do not install and contact us.</p>"),
        ("3. Install", "<p>Run the installer and follow the on-screen steps. The installer is small (under 100 MB) so it is usually quick.</p><p>The installer does not yet carry a publisher digital signature, so Windows may show a blue box saying “Windows protected your PC”. If it does:</p><ol><li>Make sure you downloaded the installer from tcdcad.com and completed step 2.</li><li>If the two hashes differ: do not run the file, delete it.</li><li>If they are identical: choose “More info”, then “Run anyway”.</li></ol><p>You do not need to turn off any Windows protection. If your organization manages the computer, ask the person in charge first.</p>"),
        ("4. Open your first drawing", "<p>Open TCD CAD and choose to open a .dwg or .dxf file. For the first try, use a <strong>copy</strong> of a real drawing and always keep the original.</p>"),
        ("Supported formats", "<p>Based on internal checks with sample drawings.</p><div class=\"tablewrap\"><table><thead><tr><th>Item</th><th>Support</th></tr></thead><tbody><tr><td>Open DWG</td><td>Generations R14, 2000, 2004, 2007, 2010, 2013 and 2018 (the 2018 generation is shared by CAD versions from 2018 onward).</td></tr><tr><td>Open DXF</td><td>DXF 2000 and 2018. R12 DXF opens, within the limits of the R12 format itself.</td></tr><tr><td>Save DWG</td><td>Drawings that start in generation 2007 or later are saved in the same generation. Drawings that start as R14, 2000 or 2004 are saved as generation 2004.</td></tr><tr><td>Save DXF</td><td>Yes.</td></tr><tr><td>Export PDF</td><td>Yes, vector lines.</td></tr><tr><td>Not supported yet</td><td>3D objects (solids, surfaces), creating new dynamic blocks, converting PDF into line work.</td></tr></tbody></table></div><p class=\"small muted\">Complex files may contain objects that are not fully displayed yet. Try a copy first and always keep the original.</p>"),
        ("5. Try the dedicated tools", "<p>The software includes tools for construction work: batch printing by title block, TCVN3/VNI to Unicode conversion. Each tool has its own guide in the list below. Results produced by the software are for reference only; check them before construction.</p>"),
        ("Using the AI assistant", "<p>The AI assistant is not feature-locked but needs an API key from the AI provider (Claude). You create the key in your own account, enter it in the assistant settings inside the software and pay the provider yourself. Do not share your key. What you ask goes from your computer to the AI provider.</p>"),
        ("6. Uninstall", "<p>Open Windows Settings, go to Apps, select TCD CAD and uninstall. Your drawings are separate files on your computer and are not deleted.</p>"),
        ("7. Bugs or support", "<p>Contact us by email or Zalo in the <a href=\"/en/#contact\">Contact</a> section. Tell us the version (shown in the software), what you were doing and the problem. Send a drawing only if you want to; before sending, read the <a href=\"/en/privacy.html\">Privacy Policy</a>.</p>"),
    ],
),
}


def guide(lang):
    g = G[lang]
    secs = "".join(f"<h2>{h}</h2>\n{b}\n" for h, b in g["secs"])
    body = f"""<div class="page-head"><div class="wrap"><h1>{g['h1']}</h1><p class="muted">{g['lead']}</p></div></div>
<div class="wrap"><div class="prose">
{secs}{tool_index(lang)}</div></div>"""
    return shell(lang, "guide.html", g["title"], g["desc"], body)


if __name__ == "__main__":
    write("index.html", home("vi"))
    write("en/index.html", home("en"))
    write("guide.html", guide("vi"))
    write("en/guide.html", guide("en"))
