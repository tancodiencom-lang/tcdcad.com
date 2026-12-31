import json, re
from html import unescape
from common import *
from tools import tool_index


def may_doc(lang, t):
    """Phần cho máy tìm kiếm và trợ lý AI đọc (schema.org, JSON-LD): cùng chữ với trang, không thêm lời.
    Là dữ liệu, không phải mã chạy, nên CSP không chặn. Không ghi giá và số bản (đổi theo lúc phát hành)."""
    chu = lambda h: re.sub(r"\s+", " ", unescape(re.sub(r"<[^>]+>", " ", h))).replace(" .", ".").replace(" ,", ",").strip()
    trang = SITE + url(lang, "")
    hang = {"@type": "Organization", "name": "TCD software", "url": SITE + "/", "logo": SITE + "/assets/img/apple-touch-icon.png", "sameAs": [FB, YT]}
    d = {"@context": "https://schema.org", "@graph": [
        {"@type": "SoftwareApplication", "name": "TCD CAD", "applicationCategory": "DesignApplication", "operatingSystem": "Windows",
         "description": t["desc"], "url": trang, "image": SITE + "/assets/img/og-image.png", "inLanguage": ["vi", "en"],
         "softwareHelp": SITE + prefix(lang) + "/guide", "releaseNotes": SITE + prefix(lang) + "/changelog", "publisher": hang},
        {"@type": "FAQPage", "inLanguage": lang, "mainEntity": [
            {"@type": "Question", "name": chu(q), "acceptedAnswer": {"@type": "Answer", "text": chu(a)}} for q, a in t["faq"]]}]}
    return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False).replace("<", "\\u003c") + "</script>\n"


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
    title="TCD CAD – Phần mềm vẽ CAD tích hợp trợ lý AI, mở và lưu .dwg, .dxf",
    desc="TCD CAD là phần mềm vẽ CAD 2D có trợ lý AI ngay trong khung vẽ: gõ yêu cầu bằng tiếng Việt, trợ lý vẽ, sửa và đọc bản vẽ. Chọn mô hình AI, xem dự toán chi phí trước khi chạy, hoàn tác bất cứ lúc nào. Mở và lưu tệp .dwg, .dxf.",
    eyebrow="Phần mềm CAD tích hợp AI · Bản miễn phí",
    h1="Vẽ CAD bằng cách nói chuyện với trợ lý AI",
    lead="TCD CAD là phần mềm vẽ 2D có <strong>trợ lý AI ngay trong khung vẽ</strong>. Gõ yêu cầu bằng tiếng Việt, trợ lý gõ lệnh CAD thật để vẽ, sửa và đọc bản vẽ giúp bạn. Bạn chọn mô hình AI, xem dự toán chi phí trước khi chạy và hoàn tác bất cứ lúc nào. Vẫn mở và lưu <strong>.dwg</strong>, <strong>.dxf</strong>.",
    cta2="Xem AI làm việc", meta="Dành cho Windows · Có bản miễn phí · Dùng khoá Claude của riêng bạn",
    art="ai-hero-vi", art_alt="Trợ lý AI trong TCD CAD vừa vẽ xong một căn phòng theo yêu cầu bằng tiếng Việt",
    ai_h="Trợ lý AI làm việc cùng bạn trong khung vẽ",
    ai_lead="Không phải một cửa sổ chat rời rạc: trợ lý nằm cạnh bản vẽ, nhìn thấy bản vẽ đang mở và làm việc bằng chính các lệnh CAD của phần mềm.",
    ai=[
        ("→", "Nói là vẽ", "Gõ “Vẽ phòng 4 x 5 m, tường dày 110”. Trợ lý gõ từng lệnh CAD thật; bạn thấy bản vẽ hiện ra và từng lệnh trên khung lệnh."),
        ("?", "Hiểu bản vẽ đang mở", "Hỏi “Bản vẽ này có những gì?”. Trợ lý đọc bản vẽ rồi trả lời: layer nào, bao nhiêu đối tượng, kích thước ngoài, có block hay không."),
        ("+", "Thêm, sửa, ghi kích thước", "Nhờ thêm cửa đi và cửa sổ, ghi tên phòng, ghi kích thước bao quanh, tạo layer, đặt nội thất đúng kích thước. Nói tiếp để chỉnh."),
        ("#", "Đếm và thống kê", "Nhờ đếm block theo loại hoặc đếm đối tượng trên một layer, khỏi đếm tay."),
        ("⇄", "Chọn mô hình AI", "Opus giỏi nhất, Sonnet nhanh và rẻ hơn, Haiku rẻ nhất, hoặc Tự động: mô hình nhẹ cho câu hỏi, mô hình mạnh cho việc vẽ và sửa."),
        ("đ", "Dự toán trước khi chạy", "Mỗi yêu cầu có dòng dự toán chi phí. Việc tốn kém thì phần mềm hỏi lại bạn trước khi chạy. Xong có so dự toán với thực tế."),
        ("▮", "Hạn mức hằng tháng", "Đặt số tiền tối đa mỗi tháng. Đầu khung luôn hiện số đã dùng so với hạn mức."),
        ("↶", "Hoàn tác bằng lời", "Chưa đúng ý? Gõ “hoàn tác” hoặc bấm U. Trợ lý quay lại đúng bước vừa làm và báo phần còn lại."),
    ],
    ai_note="Trợ lý là công cụ hỗ trợ và có thể hiểu sai yêu cầu. Hãy kiểm tra bản vẽ sau mỗi lần làm, nhất là kích thước và vị trí; luôn giữ bản gốc.",
    ai_more="Xem hướng dẫn Trợ lý AI chi tiết",
    how_h="Cách làm việc: ba bước",
    how=[
        ("1", "Gõ yêu cầu", "Nêu việc cần làm bằng lời thường, kèm kích thước, layer, vị trí nếu có. Chưa biết bắt đầu từ đâu thì bấm gợi ý có sẵn."),
        ("2", "Xem dự toán", "Phần mềm báo khoảng chi phí và mô hình đang dùng. Việc lớn thì hỏi bạn có chạy tiếp không."),
        ("3", "Kiểm tra, chỉnh hoặc hoàn tác", "Xem bản vẽ và câu trả lời của trợ lý. Nói tiếp để chỉnh, hoặc hoàn tác."),
    ],
    p_h="Có bản vẽ phải đồ lại bằng tay?", p_lead="Để AI vẽ giúp trên TCD CAD. Vẽ xong đặt cạnh bản gốc xem khớp chưa.", p_play="Phát video",
    d_h="Xem trợ lý AI làm việc", d_lead="Ảnh chụp thật từ phần mềm.",
    d_video="Phát video: trợ lý AI trong TCD CAD", d_video_cap="Video: trợ lý AI trong TCD CAD.",
    shots=[
        ("dutoan", "Dự toán chi phí hiện ngay khi gửi yêu cầu, kèm mô hình được chọn.", "Khung Trợ lý AI đang xử lý yêu cầu vẽ phòng, hiện dòng dự toán chi phí"),
        ("mohinh", "Chọn mô hình AI và hạn mức hằng tháng trong phần cài đặt của trợ lý.", "Danh sách chọn mô hình AI trong cài đặt của trợ lý"),
        ("traloi", "Hỏi về bản vẽ và nhận câu trả lời ngay trong khung bên cạnh.", "Trợ lý AI trả lời câu hỏi về nội dung bản vẽ đang mở"),
        ("hoantac", "Hoàn tác bằng lời: trợ lý quay lại đúng bước vừa làm.", "Trợ lý AI hoàn tác bước vừa làm theo yêu cầu bằng lời"),
    ],
    why_h="Vì sao chọn TCD CAD",
    why_lead="AI hữu ích khi bạn kiểm soát được nó.",
    why=[
        ("AI", "AI trong tầm kiểm soát của bạn", "Bạn chọn mô hình, thấy dự toán trước khi chạy, đặt hạn mức tháng và hoàn tác được. Dùng khoá API Claude của chính bạn; trợ lý không bị khoá tính năng."),
        ("DWG", "Vẫn là phần mềm CAD thật", "Mở và lưu .dwg, .dxf, xuất PDF, gõ lệnh quen thuộc. Trợ lý chỉ là một cách làm việc thêm; bạn vẫn vẽ bằng tay bất cứ lúc nào."),
        ("✔", "Miễn phí cũng phải ổn định", "Phần mềm vẽ là công cụ làm việc hằng ngày; treo máy hay mất tệp là mất giờ công. TCD CAD có kiểm thử tự động, nhật ký cập nhật công khai có ngày, và đội ngũ công ty đứng sau hỗ trợ."),
    ],
    who_h="Dành cho ai", who_lead="Bất kỳ ai làm việc hằng ngày với bản vẽ 2D.",
    who=[
        ("▦", "Kiến trúc sư, thiết kế", "Dựng nhanh mặt bằng, thêm cửa, ghi kích thước bằng lời; in ra nhiều tờ theo đúng khung tên."),
        ("✚", "Kỹ sư kết cấu, cơ điện", "Mở bản vẽ do bên khác gửi, hỏi trợ lý bản vẽ có gì, chỉnh sửa và lưu lại thành tệp .dwg, .dxf."),
        ("▣", "Thiết kế nội thất", "Đặt nội thất đúng kích thước, làm việc nhanh trên bản vẽ nhiều lớp, rồi xuất PDF gửi khách."),
        ("Σ", "Nhà thầu, đội thi công", "Mở bản vẽ nhận từ thiết kế, đếm nhanh, chỉnh nhanh và in ra nhiều tờ cho công trường."),
    ],
    steps_h="Bắt đầu trong 3 bước",
    steps=[
        ("1", "Tải bộ cài", "Bấm “Tải bản miễn phí” ở mục Tải về."),
        ("2", "Cài đặt và nhập khoá Claude", "Chạy bộ cài (dưới 100 MB). Mở Trợ lý AI, dán khoá API Claude của bạn, chọn mô hình, đặt hạn mức."),
        ("3", "Vẽ hoặc hỏi", "Gõ yêu cầu cho trợ lý, hoặc mở tệp .dwg, .dxf của bạn và làm việc như thường."),
    ],
    f_h="Nền tảng CAD", f_lead="Những điều bạn dùng hằng ngày, làm gọn và nhanh.",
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
    ],
    priv_h="Bản vẽ của bạn ở trên máy của bạn",
    priv_t="Bản vẽ được xử lý ngay trên máy tính của bạn và chúng tôi không tải bản vẽ lên máy chủ. Khi bạn dùng trợ lý AI, nội dung bạn hỏi và thông tin về bản vẽ mà trợ lý cần để trả lời được gửi trực tiếp từ máy bạn tới nhà cung cấp AI bằng khoá của bạn, không qua máy chủ của chúng tôi. Website không dùng cookie theo dõi. Chi tiết trong <a href=\"/privacy.html\">Chính sách quyền riêng tư</a>.",
    dl_h="Tải TCD CAD", dl_lead="Bản miễn phí cho Windows, đã có sẵn trợ lý AI.",
    dl_btn="Tải bản miễn phí", dl_ver="Phiên bản", dl_date="Ngày phát hành", dl_size="Dung lượng",
    dl_terms="Khi tải và dùng, bạn đồng ý với <a href=\"/terms.html\">Điều khoản sử dụng</a>.",
    dl_soon_h="Chưa có bản tải", dl_soon_t="Bộ cài đang được chuẩn bị. Để lại email, chúng tôi sẽ báo khi có bản tải.",
    faq_h="Hỏi đáp",
    faq=[
        ("TCD CAD là gì?", "<p>TCD CAD là phần mềm vẽ 2D tích hợp trợ lý AI của TCD software. Phần mềm mở và lưu tệp .dwg, .dxf, và có thêm công cụ cho công việc bản vẽ xây dựng tại Việt Nam.</p>"),
        ("Trợ lý AI làm được những gì?", "<p>Trợ lý nhận yêu cầu bằng tiếng Việt hoặc tiếng Anh và thực hiện bằng các lệnh CAD của phần mềm: vẽ, thêm cửa, ghi tên phòng và kích thước, tạo layer, đếm đối tượng, đọc và mô tả bản vẽ đang mở. Xem <a href=\"/ai.html\">hướng dẫn Trợ lý AI</a>.</p>"),
        ("Dùng trợ lý AI tốn bao nhiêu?", "<p>Tuỳ mô hình và độ dài yêu cầu. Trong thử nghiệm của chúng tôi, một yêu cầu vẽ đơn giản thường chỉ vài nghìn đồng. Phần mềm báo dự toán trước khi chạy, hỏi lại khi việc tốn kém, và bạn đặt hạn mức chi mỗi tháng (mặc định 300.000 đồng). Chi phí do nhà cung cấp AI tính vào tài khoản của bạn.</p>"),
        ("Trợ lý AI có bắt buộc không?", "<p>Không bắt buộc. Trợ lý không bị khoá tính năng; bạn nhập khoá API Claude của chính mình và dùng theo nhu cầu. Không dùng trợ lý thì phần mềm vẫn vẽ, mở, lưu và in như một phần mềm CAD bình thường.</p>"),
        ("TCD CAD mở và lưu được những phiên bản tệp nào?", "<p>Mở DWG các đời từ R14 đến 2018, mở và lưu DXF, xuất PDF. Xem bảng chi tiết ở trang <a href=\"/guide.html\">Hướng dẫn</a>.</p>"),
        ("TCD CAD chạy trên hệ điều hành nào?", "<p>Hiện có bản cho Windows.</p>"),
        ("Bản miễn phí có tốn tiền không?", '<p>Không. Bản miễn phí tải và dùng không cần thanh toán (riêng chi phí dùng trợ lý AI do nhà cung cấp AI tính theo khoá của bạn). Quy định của bản miễn phí nằm trong <a href="/terms.html">Điều khoản sử dụng</a> và có thể thay đổi, chúng tôi sẽ báo trước.</p>'),
        ("Bản vẽ của tôi có bị tải lên máy chủ không?", '<p>Không tải lên máy chủ của chúng tôi. Khi dùng trợ lý AI, nội dung bạn hỏi và thông tin về bản vẽ mà trợ lý cần để trả lời được gửi từ máy bạn tới nhà cung cấp AI. Chi tiết ở <a href="/privacy.html">Quyền riêng tư</a>.</p>'),
        ("Tôi có cần mã kích hoạt (key) không?", "<p>Không cần để bắt đầu; tải về là dùng được ngay. Bản miễn phí có giới hạn in/xuất PDF; khi đạt giới hạn, phần mềm sẽ hỏi mã kích hoạt để tiếp tục. Chi tiết trong <a href=\"/terms.html\">Điều khoản sử dụng</a>.</p>"),
        ("Tôi có thể tin hoàn toàn vào kết quả phần mềm tạo ra không?", "<p>Không. TCD CAD và trợ lý AI là công cụ hỗ trợ, AI có thể hiểu sai yêu cầu. Người hành nghề cần tự kiểm tra bản vẽ, kích thước, kết cấu và khối lượng trước khi thi công.</p>"),
        ("Làm sao biết tệp tải về đúng bản gốc?", '<p>So mã SHA-256 của tệp bạn đã tải với mã ghi trong <a href="/guide.html">Hướng dẫn</a>, mục 2.</p>'),
        ("Tôi xem phiên bản mới và thay đổi ở đâu?", '<p>Phiên bản mới và nội dung thay đổi được đăng ở <a href="/changelog.html">Nhật ký cập nhật</a>, kèm ngày phát hành.</p>'),
        ("Gặp lỗi hoặc muốn góp ý thì làm thế nào?", "<p>Liên hệ qua email hoặc Zalo ở mục Liên hệ. Mô tả việc bạn đang làm và lỗi gặp phải. Chỉ gửi bản vẽ khi bạn muốn và đồng ý.</p>"),
        ("TCD CAD có liên quan tới Autodesk hay Anthropic không?", "<p>Không. AutoCAD và DWG là nhãn hiệu của Autodesk, Inc. Claude là nhãn hiệu của Anthropic, PBC.</p>"),
    ],
    c_h="Góp ý và liên hệ", c_lead="Phần mềm đang ở giai đoạn thử nghiệm, phản hồi của bạn rất quan trọng. Gửi góp ý hoặc báo lỗi cho chúng tôi:",
),
"en": dict(
    title="TCD CAD – CAD software with a built-in AI assistant, opens and saves .dwg and .dxf",
    desc="TCD CAD is 2D CAD software with an AI assistant inside the drawing window: type a request in plain language and it draws, edits and reads your drawing. Choose the AI model, see a cost estimate before it runs, undo any time. Opens and saves .dwg and .dxf.",
    eyebrow="CAD software with built-in AI · Free edition",
    h1="Draw CAD by talking to an AI assistant",
    lead="TCD CAD is 2D drafting software with an <strong>AI assistant inside the drawing window</strong>. Type a request in plain language and the assistant runs real CAD commands to draw, edit and read your drawing. You choose the AI model, see a cost estimate before it runs, and can undo at any time. It still opens and saves <strong>.dwg</strong> and <strong>.dxf</strong>.",
    cta2="See the AI at work", meta="For Windows · Free edition available · Uses your own Claude key",
    art="ai-hero-en", art_alt="The AI assistant in TCD CAD after drawing and dimensioning a room from a plain-language request",
    ai_h="An AI assistant that works with you in the drawing window",
    ai_lead="Not a separate chat window: the assistant sits next to your drawing, sees the drawing you have open and works through the software's own CAD commands.",
    ai=[
        ("→", "Say it, get it drawn", "Type “Draw a 4 x 5 m room with 110 mm walls”. The assistant types real CAD commands; you watch the drawing appear and every command on the command line."),
        ("?", "Understands the open drawing", "Ask “What is in this drawing?”. The assistant reads it and answers: which layers, how many objects, overall size, whether there are blocks."),
        ("+", "Add, edit, dimension", "Ask for doors and windows, room names, overall dimensions, new layers, furniture at exact sizes. Keep talking to refine."),
        ("#", "Count and summarise", "Ask it to count blocks by type or objects on a layer instead of counting by hand."),
        ("⇄", "Choose the AI model", "Opus is the most capable, Sonnet faster and cheaper, Haiku cheapest, or Automatic: a light model for questions, a strong one for drawing and editing."),
        ("đ", "Estimate before it runs", "Every request shows an estimated cost. For a costly job the software asks you to confirm first. Afterwards it compares the estimate with the actual cost."),
        ("▮", "Monthly limit", "Set the most you want to spend each month. The top of the panel always shows what you have used against the limit."),
        ("↶", "Undo by voice", "Not what you wanted? Type “undo” or press U. The assistant goes back exactly one step and tells you what is left."),
    ],
    ai_note="The assistant is a support tool and can misread a request. Check the drawing after each job, especially dimensions and positions, and always keep the original.",
    ai_more="Read the detailed AI assistant guide",
    how_h="How it works: three steps",
    how=[
        ("1", "Type a request", "Say what you need in plain language, with sizes, layers and positions if you have them. Not sure where to start? Press one of the built-in suggestions."),
        ("2", "See the estimate", "The software shows the approximate cost and the model in use. For a big job it asks whether to go ahead."),
        ("3", "Check, refine or undo", "Look at the drawing and the assistant's answer. Keep talking to refine it, or undo."),
    ],
    p_h="Redrawing a plan by hand?", p_lead="Let AI draw it for you in TCD CAD, then put it next to the original and compare.", p_play="Play video",
    d_h="See the AI assistant at work", d_lead="Real screenshots from the software.",
    d_video="Play video: the AI assistant in TCD CAD", d_video_cap="Video: the AI assistant in TCD CAD.",
    shots=[
        ("dutoan", "The cost estimate appears as soon as you send a request, with the model in use.", "The AI Assistant panel working on a room request and showing a cost estimate"),
        ("mohinh", "Choose the AI model and the monthly limit in the assistant settings.", "The model drop-down in the assistant settings"),
        ("traloi", "Ask about the drawing and get the answer in the panel beside it.", "The AI assistant describing what it added to the open drawing"),
        ("hoantac", "Undo by voice: the assistant goes back exactly one step.", "The AI assistant undoing the last step on request"),
    ],
    why_h="Why TCD CAD",
    why_lead="AI is useful when you stay in control of it.",
    why=[
        ("AI", "AI under your control", "You choose the model, see the estimate before it runs, set a monthly limit and can undo. It uses your own Claude API key; the assistant is not feature-locked."),
        ("DWG", "Still real CAD software", "Open and save .dwg and .dxf, export PDF, type familiar commands. The assistant is one more way to work; you can still draw by hand at any moment."),
        ("✔", "Free should still be stable", "Drawing software is a daily work tool; a freeze or lost file costs working hours. TCD CAD has automated testing, a public dated changelog, and a company behind it offering support."),
    ],
    who_h="Who it is for", who_lead="Anyone who works with 2D drawings every day.",
    who=[
        ("▦", "Architects and designers", "Block out plans quickly, add doors and dimensions by voice; print many sheets with the right title blocks."),
        ("✚", "Structural and MEP engineers", "Open drawings sent by others, ask the assistant what is in them, edit and save as .dwg or .dxf."),
        ("▣", "Interior designers", "Place furniture at exact sizes, work fast on drawings with many layers, then export PDFs for clients."),
        ("Σ", "Contractors and site teams", "Open drawings received from designers, count quickly, adjust quickly and print many sheets for the site."),
    ],
    steps_h="Get started in 3 steps",
    steps=[
        ("1", "Download the installer", "Press “Download free version” in the Download section."),
        ("2", "Install and enter your Claude key", "Run the installer (under 100 MB). Open the AI Assistant, paste your Claude API key, choose a model and set a limit."),
        ("3", "Draw or ask", "Type a request to the assistant, or open your .dwg or .dxf file and work as usual."),
    ],
    f_h="The CAD foundation", f_lead="What you use every day, made lean and fast.",
    f_core="Drafting core",
    core=[
        ("DWG", "Open and save .dwg, .dxf", "Work directly with the drawing files you already have, with no intermediate conversion."),
        ("⚡", "Fast start-up", "Launch and start drawing without a long wait."),
        ("▤", "Heavy drawings stay smooth", "Zoom and pan large drawings comfortably."),
        ("↓", "Small installer", "Under 100 MB, quick to download and install on office PCs."),
        ("⌨", "Familiar commands", "Type commands the way CAD users are used to; less relearning."),
        ("VI", "Vietnamese interface", "Interface and guides in Vietnamese, plus English, made for drafting work in Vietnam."),
    ],
    f_vn="Tools for Vietnamese construction work",
    f_vn_lead="Tasks repeated every day in design offices and on site, packaged so you do them once.",
    vn=[
        ("🖨", "Batch printing by title block", "A drawing with many title blocks? Type INKHUNG to print or export PDF in one go: one file for the whole set or one per sheet."),
        ("Aa", "TCVN3/VNI to Unicode text conversion", "Old drawings showing strange characters instead of Vietnamese text? Convert to Unicode to read, search and print correctly."),
    ],
    priv_h="Your drawings stay on your computer",
    priv_t="Drawings are processed on your own computer and we do not upload them to a server. When you use the AI assistant, what you ask and the information about the drawing that the assistant needs to answer go directly from your computer to the AI provider using your own key, not through our servers. This website uses no tracking cookies. Details in the <a href=\"/en/privacy.html\">Privacy Policy</a>.",
    dl_h="Download TCD CAD", dl_lead="Free edition for Windows, with the AI assistant included.",
    dl_btn="Download free version", dl_ver="Version", dl_date="Release date", dl_size="Size",
    dl_terms="By downloading and using it you agree to the <a href=\"/en/terms.html\">Terms of Use</a>.",
    dl_soon_h="Download not available yet", dl_soon_t="The installer is being prepared. Leave your email and we will tell you when it is ready.",
    faq_h="FAQ",
    faq=[
        ("What is TCD CAD?", "<p>TCD CAD is 2D drafting software with a built-in AI assistant, from TCD software. It opens and saves .dwg and .dxf files and adds tools for construction drawing work in Vietnam.</p>"),
        ("What can the AI assistant do?", "<p>It takes requests in Vietnamese or English and carries them out with the software's CAD commands: drawing, adding doors, room names and dimensions, creating layers, counting objects, and reading and describing the open drawing. See the <a href=\"/en/ai.html\">AI assistant guide</a>.</p>"),
        ("How much does the AI assistant cost to use?", "<p>It depends on the model and the length of the request. In our own tests a simple drawing request usually costs only a few thousand dong. The software shows an estimate before it runs, asks again for costly jobs, and you set a monthly spending limit (300,000 dong by default). The AI provider charges the cost to your own account.</p>"),
        ("Is the AI assistant required?", "<p>No. The assistant is not feature-locked; you enter your own Claude API key and use it as needed. Without it the software still draws, opens, saves and prints like ordinary CAD software.</p>"),
        ("Which file versions can TCD CAD open and save?", "<p>It opens DWG generations R14 to 2018, opens and saves DXF, and exports PDF. See the detailed table in the <a href=\"/en/guide.html\">Guide</a>.</p>"),
        ("Which operating system does it run on?", "<p>There is a Windows version.</p>"),
        ("Does the free edition cost anything?", '<p>No. The free edition can be downloaded and used without payment (only the cost of using the AI assistant is charged by the AI provider to your key). Its rules are in the <a href="/en/terms.html">Terms of Use</a> and may change with advance notice.</p>'),
        ("Are my drawings uploaded to a server?", '<p>Not to our servers. When you use the AI assistant, what you ask and the information about the drawing that the assistant needs to answer go from your computer to the AI provider. See <a href="/en/privacy.html">Privacy</a>.</p>'),
        ("Do I need an activation code (key)?", "<p>Not to get started; download and use it right away. The free edition has a print/PDF export limit; when you reach it, the software asks for an activation code to continue. Details in the <a href=\"/en/terms.html\">Terms of Use</a>.</p>"),
        ("Can I fully rely on the results the software produces?", "<p>No. TCD CAD and the AI assistant are support tools, and the AI can misread a request. Professionals must check drawings, dimensions, structure and quantities themselves before construction.</p>"),
        ("How do I know the download is genuine?", '<p>Compare the SHA-256 hash of the file you downloaded with the hash given in the <a href="/en/guide.html">Guide</a>, step 2.</p>'),
        ("Where do I see new versions and changes?", '<p>New versions and their changes are posted in the <a href="/en/changelog.html">Changelog</a> with release dates.</p>'),
        ("What if I hit a bug or want to give feedback?", "<p>Contact us by email or Zalo in the Contact section. Describe what you were doing and the problem. Send a drawing only if you want to and agree.</p>"),
        ("Is TCD CAD affiliated with Autodesk or Anthropic?", "<p>No. AutoCAD and DWG are trademarks of Autodesk, Inc. Claude is a trademark of Anthropic, PBC.</p>"),
    ],
    c_h="Feedback and contact", c_lead="The software is in a testing phase and your feedback matters. Send us feedback or a bug report:",
),
}


def card(ic, t, d):
    return f'<div class="card"><div class="ico" aria-hidden="true">{ic}</div><h3>{t}</h3><p>{d}</p></div>'


def steps_html(items):
    return "".join(f'<li class="step"><span class="num" aria-hidden="true">{n}</span><div><h3>{h}</h3><p>{d}</p></div></li>' for n, h, d in items)


def shots_html(lang, t):
    out = ""
    for k, cap, alt in t["shots"]:
        out += (f'<figure class="shot"><img src="/assets/img/ai-{k}-{lang}.webp" width="1400" height="846" loading="lazy" decoding="async" alt="{esc(alt)}">'
                f'<figcaption>{cap}</figcaption></figure>')
    return out


def video_html(lang, t):
    return (f'<figure class="vid" data-video hidden><div class="vbox"><button type="button" data-title="{esc(t["d_video"])}">'
            f'<img src="/assets/img/ai-dutoan-{lang}.webp" width="1400" height="846" loading="lazy" alt=""><span class="play" aria-hidden="true">▶</span>'
            f'<span class="sr">{t["d_video"]}</span></button></div><figcaption>{t["d_video_cap"]}</figcaption></figure>')


# Phim quảng bá: (mã YouTube, ảnh bìa trong assets/img, chữ dưới phim vi, en). Thêm phim mới thì thêm một dòng; phim đầu hiện to, các phim sau xếp hai cột.
PROMO = [
    ("9EBTIYSDdC4", "phim-mat-bang", "Tường, sàn, cầu thang, điện nước, ghi đủ 31 kích thước.", "Walls, floors, stairs, wiring and piping, and all 31 dimensions."),
    ("nDo7liuu_Ks", "phim-dung-tuong", "Dựng tường, lát sàn, ghi tên phòng rồi kê nội thất.", "Walls, floors, room names, then the furniture."),
    ("sutcQ-ZSDJs", "phim-nam-tang", "Năm tầng nhà, năm mặt bằng vẽ lần lượt.", "Five storeys, five floor plans, one after another."),
]
# phim của mục công cụ riêng (không phải phim AI vẽ nên không để chung với PROMO)
PHIM_IN = ("iteusoGJ9Ps", "phim-in-hang-loat", "In 15 tờ ra một tệp PDF, rồi in cả thư mục bản vẽ.", "Fifteen sheets into one PDF, then a whole folder of drawings.")


def phim_html(lang, t, ma, bia, vi, en):
    nhan = esc(f"{t['p_play']}: {vi if lang == 'vi' else en}")
    return (f'<figure class="vid" data-video data-yt="{ma}" hidden><div class="vbox"><button type="button" data-title="{nhan}">'
            f'<img src="/assets/img/{bia}.webp" width="1280" height="720" loading="lazy" alt=""><span class="play" aria-hidden="true">▶</span>'
            f'<span class="sr">{nhan}</span></button></div><figcaption>{vi if lang == "vi" else en}</figcaption></figure>')


def promo_html(lang, t):
    sau = "".join(phim_html(lang, t, *p) for p in PROMO[1:])
    return phim_html(lang, t, *PROMO[0]) + (f'<div class="grid c2">{sau}</div>' if sau else "")


def home(lang):
    t = T[lang]
    ai = "".join(card(*c) for c in t["ai"])
    core = "".join(card(*c) for c in t["core"])
    vn = "".join(card(*c) for c in t["vn"])
    who = "".join(card(*c) for c in t["who"])
    why = "".join(card(*c) for c in t["why"])
    faq = "".join(f"<details><summary>{q}</summary><div class=\"ans\">{a}</div></details>" for q, a in t["faq"])
    ai_url = url(lang, "ai.html")
    body = f"""<section class="hero">
  <div class="wrap">
    <div>
      <span class="eyebrow">{t['eyebrow']}</span>
      <h1>{t['h1']}</h1>
      <p class="lead">{t['lead']}</p>
      <div class="hero-actions">
        <a class="btn btn-accent" href="#download" data-download>{t['dl_btn']}</a>
        <a class="btn btn-ghost" href="#ai">{t['cta2']}</a>
      </div>
      <p class="hero-meta">{t['meta']}</p>
    </div>
    <div class="hero-art"><img src="/assets/img/{t['art']}.webp" width="1400" height="879" alt="{esc(t['art_alt'])}" fetchpriority="high"></div>
  </div>
</section>

<section id="phim" class="alt">
  <div class="wrap">
    <div class="section-head"><h2>{t['p_h']}</h2><p class="lead">{t['p_lead']}</p></div>
    {promo_html(lang, t)}
  </div>
</section>

<section id="ai">
  <div class="wrap">
    <div class="section-head"><h2>{t['ai_h']}</h2><p class="lead">{t['ai_lead']}</p></div>
    <div class="grid c4">{ai}</div>
    <p class="muted ai-note">{t['ai_note']} <a href="{ai_url}">{t['ai_more']}</a></p>
  </div>
</section>

<section id="how" class="alt">
  <div class="wrap">
    <div class="section-head"><h2>{t['how_h']}</h2></div>
    <ol class="steps">{steps_html(t['how'])}</ol>
  </div>
</section>

<section id="demo">
  <div class="wrap">
    <div class="section-head"><h2>{t['d_h']}</h2><p class="lead">{t['d_lead']}</p></div>
    {video_html(lang, t)}
    <div class="grid c2">{shots_html(lang, t)}</div>
  </div>
</section>

<section id="why" class="alt">
  <div class="wrap">
    <div class="section-head"><h2>{t['why_h']}</h2><p class="lead">{t['why_lead']}</p></div>
    <div class="grid c3">{why}</div>
  </div>
</section>

<section id="who">
  <div class="wrap">
    <div class="section-head"><h2>{t['who_h']}</h2><p class="lead">{t['who_lead']}</p></div>
    <div class="grid c4">{who}</div>
  </div>
</section>

<section id="steps" class="alt">
  <div class="wrap">
    <div class="section-head"><h2>{t['steps_h']}</h2></div>
    <ol class="steps">{steps_html(t['steps'])}</ol>
  </div>
</section>

<section id="features">
  <div class="wrap">
    <div class="section-head"><h2>{t['f_h']}</h2><p class="lead">{t['f_lead']}</p></div>
    <h3 class="sub">{t['f_core']}</h3>
    <div class="grid c3">{core}</div>
    <h3 class="sub">{t['f_vn']}</h3>
    <p class="muted narrow">{t['f_vn_lead']}</p>
    <div class="grid c2">{vn}</div>
    {phim_html(lang, t, *PHIM_IN)}
  </div>
</section>

<section id="privacy-note" class="alt">
  <div class="wrap">
    <div class="section-head"><h2>{t['priv_h']}</h2><p class="lead">{t['priv_t']}</p></div>
  </div>
</section>

<section id="download">
  <div class="wrap">
    <div class="section-head"><h2>{t['dl_h']}</h2><p class="lead">{t['dl_lead']}</p></div>
    <div class="dl">
      <div class="card">
        <ul class="facts">
          <li><span class="k">{t['dl_ver']}</span><strong data-v="version">—</strong></li>
          <li><span class="k">{t['dl_date']}</span><strong data-v="date">—</strong></li>
          <li><span class="k">{t['dl_size']}</span><strong data-v="size">—</strong></li>
        </ul>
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

<section id="faq" class="alt">
  <div class="wrap">
    <div class="section-head"><h2>{t['faq_h']}</h2></div>
    <div class="narrow">{faq}</div>
  </div>
</section>

<section id="contact">
  <div class="wrap">
    <div class="section-head"><h2>{t['c_h']}</h2><p class="lead">{t['c_lead']}</p></div>
    <div class="narrow-sm">{feedback_form(lang)}</div>
    <ul class="facts narrow-sm">
      <li data-needs="contact.email" hidden><span class="k">Email</span><a data-cfg-href="contact.email" data-cfg-kind="mail"></a></li>
      <li data-needs="contact.zalo" hidden><span class="k">Zalo</span><a data-cfg-href="contact.zalo" data-cfg-kind="zalo"></a></li>
      <li><span class="k">Facebook</span><a href="{FB}" {SOC}>facebook.com/tcdcadsoftware</a></li>
      <li><span class="k">YouTube</span><a href="{YT}" {SOC}>TCD CAD</a></li>
    </ul>
  </div>
</section>"""
    return shell(lang, "", t["title"], t["desc"], body, extra_head=may_doc(lang, t))


# ------------------------------------------------------------------ HƯỚNG DẪN
G = {
"vi": dict(
    title="Hướng dẫn tải, cài đặt và kiểm tra tệp – TCD CAD",
    desc="Hướng dẫn tải TCD CAD, kiểm tra mã SHA-256, cài đặt, gỡ cài đặt và cách liên hệ hỗ trợ.",
    h1="Hướng dẫn", lead="Từ tải bộ cài đến lúc mở bản vẽ đầu tiên.",
    secs=[
        ("1. Tải bộ cài", "<p>Vào mục <a href=\"/#download\">Tải về</a> trên trang chủ và bấm “Tải bản miễn phí”. Nếu nút ghi “Sắp có” nghĩa là bộ cài chưa phát hành; hãy để lại email ở cùng mục để được báo.</p><p>Tệp tải về là tệp nén <span class=\"code\">TCD_CAD_Setup_…zip</span>, gồm bộ cài và lối tắt <strong>Hướng dẫn cài đặt</strong>.</p>"),
        ("2. Kiểm tra tệp tải về (nên làm)", "<p>Mỗi phiên bản có một mã SHA-256. Mã này giống như dấu vân tay của tệp: nếu tệp bị lỗi khi tải hoặc bị thay đổi, mã sẽ khác.</p><p>Mã của bản hiện tại: <span class=\"hash\" data-v=\"sha256\">—</span></p><ol><li>Mở thư mục chứa tệp vừa tải, bấm chuột phải vào khoảng trống trong khi giữ phím Shift, chọn “Open PowerShell window here” (hoặc mở PowerShell rồi chuyển tới thư mục đó).</li><li>Gõ: <span class=\"code\">Get-FileHash tên-tệp.zip -Algorithm SHA256</span> rồi Enter (tên tệp vừa tải, ví dụ TCD_CAD_Setup_1.0.3.zip).</li><li>So dãy ký tự hiện ra với mã trên website. Hai dãy phải giống hệt nhau.</li></ol><p>Nếu hai mã khác nhau, hãy xoá tệp, tải lại từ trang này. Nếu vẫn khác, đừng cài và liên hệ chúng tôi.</p>"),
        ("3. Cài đặt", "<p>Xem <a href=\"/install.html\">hướng dẫn cài đặt từng bước có ảnh</a>.</p><p>Giải nén tệp vừa tải (bấm chuột phải, chọn Extract All, tức Giải nén tất cả), rồi bấm đúp bộ cài trong thư mục vừa giải nén và làm theo các bước trên màn hình. Bộ cài nhẹ (dưới 100 MB) nên thường hoàn tất nhanh.</p><p>Bộ cài hiện chưa có chữ ký số của nhà phát hành, nên Windows có thể hiện hộp xanh “Windows protected your PC”. Khi đó:</p><ol><li>Chắc chắn bạn đã tải bộ cài từ tcdcad.com và làm bước 2.</li><li>Hai mã khác nhau: đừng chạy, hãy xoá tệp.</li><li>Hai mã giống hệt nhau: bấm “Thông tin thêm” (More info), rồi “Vẫn chạy” (Run anyway).</li></ol><p>Không cần tắt tính năng bảo vệ nào của Windows. Nếu máy do cơ quan quản lý, hãy hỏi người phụ trách máy trước.</p>"),
        ("4. Mở bản vẽ đầu tiên", "<p>Mở TCD CAD, chọn mở tệp .dwg hoặc .dxf. Nên thử trên một <strong>bản sao</strong> của bản vẽ thật trong lần đầu; luôn giữ bản gốc.</p>"),
        ("Định dạng hỗ trợ", "<p>Dựa trên kiểm tra nội bộ với các bản vẽ mẫu.</p><div class=\"tablewrap\"><table><thead><tr><th>Hạng mục</th><th>Hỗ trợ</th></tr></thead><tbody><tr><td>Mở DWG</td><td>Các đời R14, 2000, 2004, 2007, 2010, 2013 và 2018 (đời 2018 dùng chung cho các phiên bản CAD từ 2018 trở đi).</td></tr><tr><td>Mở DXF</td><td>DXF 2000 và 2018. DXF đời R12 mở được, với giới hạn của chính định dạng R12.</td></tr><tr><td>Lưu DWG</td><td>Bản vẽ gốc từ đời 2007 trở lên được lưu giữ nguyên đời. Bản vẽ gốc đời R14, 2000 hoặc 2004 được lưu ở đời 2004.</td></tr><tr><td>Lưu DXF</td><td>Có.</td></tr><tr><td>Xuất PDF</td><td>Có, nét vector.</td></tr><tr><td>Chưa hỗ trợ</td><td>Đối tượng 3D (khối, mặt), tạo block động mới, nhập PDF thành nét vẽ.</td></tr></tbody></table></div><p class=\"small muted\">Tệp phức tạp có thể có đối tượng chưa hiển thị đầy đủ. Hãy thử trên một bản sao và luôn giữ bản gốc.</p>"),
        ("5. Dùng thử công cụ riêng", "<p>Phần mềm có các công cụ cho nghề xây dựng: in hàng loạt theo khung tên, chuyển mã chữ TCVN3/VNI sang Unicode. Hướng dẫn riêng từng công cụ ở danh sách bên dưới. Kết quả do phần mềm tạo ra chỉ để tham khảo; hãy kiểm tra lại trước khi thi công.</p>"),
        ("Dùng Trợ lý AI", "<p>Trợ lý AI không bị khoá tính năng nhưng cần khoá API của nhà cung cấp AI (Claude). Bạn tự tạo khoá ở tài khoản của mình, nhập vào phần cài đặt của trợ lý trong phần mềm và tự chịu chi phí theo nhà cung cấp. Không chia sẻ khoá cho người khác. Nội dung bạn hỏi được gửi từ máy bạn tới nhà cung cấp AI. Xem <a href=\"/ai.html\">hướng dẫn Trợ lý AI chi tiết</a>.</p>"),
        ("6. Gỡ cài đặt", "<p>Vào Cài đặt của Windows, mục Ứng dụng, chọn TCD CAD và gỡ cài đặt. Bản vẽ của bạn là các tệp riêng trên máy và không bị xoá.</p>"),
        ("7. Gặp lỗi hoặc cần hỗ trợ", "<p>Liên hệ qua email hoặc Zalo ở mục <a href=\"/#contact\">Liên hệ</a>. Cho chúng tôi biết phiên bản (ghi trong phần mềm), việc bạn đang làm và lỗi gặp phải. Chỉ gửi bản vẽ khi bạn muốn; trước khi gửi, hãy đọc <a href=\"/privacy.html\">Chính sách quyền riêng tư</a>.</p>"),
    ],
),
"en": dict(
    title="Guide: download, install and verify – TCD CAD",
    desc="How to download TCD CAD, verify the SHA-256 hash, install, uninstall and get support.",
    h1="Guide", lead="From downloading the installer to opening your first drawing.",
    secs=[
        ("1. Download the installer", "<p>Go to the <a href=\"/en/#download\">Download</a> section on the home page and press “Download free version”. If the button says “Coming soon” the installer is not released yet; leave your email in the same section to be notified.</p><p>The download is a compressed file <span class=\"code\">TCD_CAD_Setup_…zip</span> with the installer and an installation guide shortcut.</p>"),
        ("2. Verify the file (recommended)", "<p>Each version has a SHA-256 hash. It works like a fingerprint of the file: if the file is damaged in transit or altered, the hash changes.</p><p>Hash of the current version: <span class=\"hash\" data-v=\"sha256\">—</span></p><ol><li>Open the folder with the downloaded file, Shift + right-click in empty space and choose “Open PowerShell window here” (or open PowerShell and go to that folder).</li><li>Type: <span class=\"code\">Get-FileHash file-name.zip -Algorithm SHA256</span> and press Enter (the file you downloaded, for example TCD_CAD_Setup_1.0.3.zip).</li><li>Compare the string shown with the hash on the website. They must be identical.</li></ol><p>If they differ, delete the file and download again from this site. If they still differ, do not install and contact us.</p>"),
        ("3. Install", "<p>See the <a href=\"/en/install.html\">step-by-step installation guide with pictures</a>.</p><p>Unzip the download (right-click it and choose Extract All), then double-click the installer in the extracted folder and follow the on-screen steps. The installer is small (under 100 MB) so it is usually quick.</p><p>The installer does not yet carry a publisher digital signature, so Windows may show a blue box saying “Windows protected your PC”. If it does:</p><ol><li>Make sure you downloaded the installer from tcdcad.com and completed step 2.</li><li>If the two hashes differ: do not run the file, delete it.</li><li>If they are identical: choose “More info”, then “Run anyway”.</li></ol><p>You do not need to turn off any Windows protection. If your organization manages the computer, ask the person in charge first.</p>"),
        ("4. Open your first drawing", "<p>Open TCD CAD and choose to open a .dwg or .dxf file. For the first try, use a <strong>copy</strong> of a real drawing and always keep the original.</p>"),
        ("Supported formats", "<p>Based on internal checks with sample drawings.</p><div class=\"tablewrap\"><table><thead><tr><th>Item</th><th>Support</th></tr></thead><tbody><tr><td>Open DWG</td><td>Generations R14, 2000, 2004, 2007, 2010, 2013 and 2018 (the 2018 generation is shared by CAD versions from 2018 onward).</td></tr><tr><td>Open DXF</td><td>DXF 2000 and 2018. R12 DXF opens, within the limits of the R12 format itself.</td></tr><tr><td>Save DWG</td><td>Drawings that start in generation 2007 or later are saved in the same generation. Drawings that start as R14, 2000 or 2004 are saved as generation 2004.</td></tr><tr><td>Save DXF</td><td>Yes.</td></tr><tr><td>Export PDF</td><td>Yes, vector lines.</td></tr><tr><td>Not supported yet</td><td>3D objects (solids, surfaces), creating new dynamic blocks, converting PDF into line work.</td></tr></tbody></table></div><p class=\"small muted\">Complex files may contain objects that are not fully displayed yet. Try a copy first and always keep the original.</p>"),
        ("5. Try the dedicated tools", "<p>The software includes tools for construction work: batch printing by title block, TCVN3/VNI to Unicode conversion. Each tool has its own guide in the list below. Results produced by the software are for reference only; check them before construction.</p>"),
        ("Using the AI assistant", "<p>The AI assistant is not feature-locked but needs an API key from the AI provider (Claude). You create the key in your own account, enter it in the assistant settings inside the software and pay the provider yourself. Do not share your key. What you ask goes from your computer to the AI provider. See the <a href=\"/en/ai.html\">detailed AI assistant guide</a>.</p>"),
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
