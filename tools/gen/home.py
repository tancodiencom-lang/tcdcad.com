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
    free_note="<strong>Lưu ý về bản miễn phí:</strong> đây là bản dùng thử <strong>beta, không dùng cho mục đích thương mại</strong>. Bản in và bản xuất PDF từ bản miễn phí có <strong>viền xung quanh</strong> ghi chú nội dung này. Cần dùng cho công việc thương mại? Liên hệ chúng tôi ở mục Liên hệ.",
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
        ("AI", "Trợ lý AI tiết kiệm thời gian", "Hỏi bằng tiếng Việt và nhờ làm những việc lặp lại ngay trong phần mềm, bớt thao tác tay. Tuỳ chọn, chỉ hoạt động khi bạn bật."),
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
        ("TCD CAD chạy trên hệ điều hành nào?", "<p>Hiện có bản cho Windows.</p>"),
        ("Bản miễn phí có tốn tiền không?", '<p>Không. Bản miễn phí tải và dùng không cần thanh toán. Đây là bản beta, không dùng cho mục đích thương mại; bản in và PDF xuất ra có viền ghi chú. Quy định của bản miễn phí nằm trong <a href="/terms.html">Điều khoản sử dụng</a> và có thể thay đổi, chúng tôi sẽ báo trước.</p>'),
        ("Bản vẽ của tôi có bị tải lên máy chủ không?", '<p>Không. Bản vẽ được xử lý ngay trên máy của bạn. Chỉ khi bạn tự bấm gửi góp ý/báo lỗi thì mới có dữ liệu được gửi đi. Chi tiết ở <a href="/privacy.html">Quyền riêng tư</a>.</p>'),
        ("Trợ lý AI có bắt buộc không?", "<p>Không. Đây là tuỳ chọn và chỉ hoạt động khi bạn bật. Khi dùng, câu hỏi bạn nhập sẽ được gửi tới nhà cung cấp AI để trả lời.</p>"),
        ("Tôi có thể tin hoàn toàn vào kết quả phần mềm tạo ra không?", "<p>TCD CAD là công cụ hỗ trợ. Người hành nghề cần tự kiểm tra bản vẽ, kích thước, kết cấu và khối lượng trước khi thi công.</p>"),
        ("Làm sao biết tệp tải về đúng bản gốc?", '<p>So mã SHA-256 hiển thị ở mục Tải về với mã của tệp bạn đã tải. Xem cách làm ở <a href="/guide.html">Hướng dẫn</a>.</p>'),
        ("Tôi xem phiên bản mới và thay đổi ở đâu?", '<p>Phiên bản mới và nội dung thay đổi được đăng ở <a href="/changelog.html">Nhật ký cập nhật</a>, kèm ngày phát hành.</p>'),
        ("Gặp lỗi hoặc muốn góp ý thì làm thế nào?", "<p>Liên hệ qua email hoặc Zalo ở mục Liên hệ. Mô tả việc bạn đang làm và lỗi gặp phải. Chỉ gửi bản vẽ khi bạn muốn và đồng ý.</p>"),
        ("TCD CAD có liên quan tới Autodesk không?", "<p>Không. AutoCAD và DWG là nhãn hiệu của Autodesk, Inc.</p>"),
    ],
    c_h="Liên hệ", c_lead="Cần hỗ trợ hoặc góp ý? Liên hệ chúng tôi qua:",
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
    free_note="<strong>Note about the free edition:</strong> it is a <strong>beta evaluation edition, not for commercial use</strong>. Prints and PDF exports from the free edition carry a <strong>border around the page</strong> stating this. Need it for commercial work? Contact us in the Contact section.",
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
        ("AI", "AI assistant that saves time", "Ask in plain language and hand off repetitive tasks inside the software, with fewer manual steps. Optional; it only works when you turn it on."),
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
        ("Which operating system does it run on?", "<p>There is a Windows version.</p>"),
        ("Does the free edition cost anything?", '<p>No. The free edition can be downloaded and used without payment. It is a beta, not for commercial use; prints and PDFs carry a border with a note. Its rules are in the <a href="/en/terms.html">Terms of Use</a> and may change with advance notice.</p>'),
        ("Are my drawings uploaded to a server?", '<p>No. Drawings are processed on your own computer. Data is sent only if you press the feedback/bug-report button yourself. See <a href="/en/privacy.html">Privacy</a>.</p>'),
        ("Is the AI assistant required?", "<p>No. It is optional and works only when you turn it on. When used, the question you type is sent to an AI provider to be answered.</p>"),
        ("Can I fully rely on the results the software produces?", "<p>TCD CAD is a support tool. Professionals must check drawings, dimensions, structure and quantities themselves before construction.</p>"),
        ("How do I know the download is genuine?", '<p>Compare the SHA-256 hash shown in the Download section with the hash of the file you downloaded. See the <a href="/en/guide.html">Guide</a>.</p>'),
        ("Where do I see new versions and changes?", '<p>New versions and their changes are posted in the <a href="/en/changelog.html">Changelog</a> with release dates.</p>'),
        ("What if I hit a bug or want to give feedback?", "<p>Contact us by email or Zalo in the Contact section. Describe what you were doing and the problem. Send a drawing only if you want to and agree.</p>"),
        ("Is TCD CAD affiliated with Autodesk?", "<p>No. AutoCAD and DWG are trademarks of Autodesk, Inc.</p>"),
    ],
    c_h="Contact", c_lead="Need help or have feedback? Reach us via:",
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
        <p class="notice">{t['free_note']}</p>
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
    <ul class="facts narrow-sm">
      <li><span class="k">Email</span><a data-cfg-href="contact.email" data-cfg-kind="mail"><span>[CẦN ĐIỀN]</span></a></li>
      <li><span class="k">Zalo</span><a data-cfg-href="contact.zalo" data-cfg-kind="zalo"><span>[CẦN ĐIỀN]</span></a></li>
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
        ("3. Cài đặt", "<p>Chạy bộ cài và làm theo các bước trên màn hình. Bộ cài nhẹ (dưới 100 MB) nên thường hoàn tất nhanh.</p>"),
        ("Lưu ý về bản miễn phí", "<p>Bản miễn phí là bản beta, không dùng cho mục đích thương mại. Bản in và PDF xuất ra từ bản này có viền xung quanh ghi chú nội dung đó.</p>"),
        ("4. Mở bản vẽ đầu tiên", "<p>Mở TCD CAD, chọn mở tệp .dwg hoặc .dxf. Nên thử trên một <strong>bản sao</strong> của bản vẽ thật trong lần đầu; luôn giữ bản gốc.</p>"),
        ("5. Dùng thử công cụ riêng", "<p>Phần mềm có các công cụ cho nghề xây dựng: in hàng loạt theo khung tên, chuyển mã chữ TCVN3/VNI sang Unicode. Hướng dẫn riêng từng công cụ ở danh sách bên dưới. Kết quả do phần mềm tạo ra chỉ để tham khảo; hãy kiểm tra lại trước khi thi công.</p>"),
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
        ("3. Install", "<p>Run the installer and follow the on-screen steps. The installer is small (under 100 MB) so it is usually quick.</p>"),
        ("About the free edition", "<p>The free edition is a beta, not for commercial use. Prints and PDFs from it carry a border around the page stating this.</p>"),
        ("4. Open your first drawing", "<p>Open TCD CAD and choose to open a .dwg or .dxf file. For the first try, use a <strong>copy</strong> of a real drawing and always keep the original.</p>"),
        ("5. Try the dedicated tools", "<p>The software includes tools for construction work: batch printing by title block, TCVN3/VNI to Unicode conversion. Each tool has its own guide in the list below. Results produced by the software are for reference only; check them before construction.</p>"),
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
