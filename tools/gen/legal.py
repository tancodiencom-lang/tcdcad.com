from common import *

CO = '<strong data-cfg="company.name">TCD software</strong>'
# Kênh liên hệ tạm thời: biểu mẫu trên website (khi có email thì điền config.js, dòng email tự hiện ở chân trang)
FORM = {"vi": '<a href="/#contact">biểu mẫu liên hệ trên website</a>', "en": '<a href="/en/#contact">contact form on the website</a>'}
MAIL = FORM["vi"]

DRAFT = {
    "vi": "Phiên bản 1.1 – có hiệu lực từ ngày 26/12/2026.",
    "en": "Version 1.1 – in effect from 26 December 2026.",
}
UPD = {"vi": "Cập nhật lần cuối: 26/12/2026", "en": "Last updated: 26 December 2026"}
# B-05: chính sách quyền riêng tư thêm đặt mua, thanh toán (Google, SePay, VietQR)
UPD_PRIVACY = {"vi": "Cập nhật lần cuối: 30/12/2026", "en": "Last updated: 30 December 2026"}


def _ngay(s):
    d, m, y = s.rsplit(" ", 1)[1].split("/")
    return f"{y}-{m}-{d}"


# B-29: phiên bản Điều khoản và Quyền riêng tư khách tích đồng ý ở trang Đặt mua; máy chủ ghi vào cột DongY của đơn.
# Lấy từ ngày cập nhật ở trên nên tự đổi khi sửa hai trang này.
BAN_DONG_Y = f"dk-{_ngay(UPD['vi'])}_rt-{_ngay(UPD_PRIVACY['vi'])}"


def page(lang, name, title, intro, sections_html, desc, upd=None):
    body = f"""<div class="page-head"><div class="wrap">
  <h1>{title}</h1>
  <p class="muted">{(upd or UPD)[lang]}</p>
</div></div>
<div class="wrap">
  <div class="verbox" role="note">{DRAFT[lang]}</div>
  <div class="prose">
{intro}
{sections_html}
  </div>
</div>"""
    return shell(lang, name, f"{title} – TCD CAD", desc, body, robots="noindex, follow")


def sec(h, content):
    return f"<h2>{h}</h2>\n{content}\n"


def ul(items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


# ---------------------------------------------------------------- TERMS
def terms(lang):
    global MAIL
    MAIL = FORM[lang]
    if lang == "vi":
        intro = f"<p>Điều khoản này áp dụng khi bạn tải, cài đặt hoặc sử dụng phần mềm TCD CAD (“Phần mềm”) và website tcdcad.com do {CO} (“Chúng tôi”) cung cấp. Khi tải hoặc dùng Phần mềm, bạn đồng ý với Điều khoản này.</p>"
        s = ""
        s += sec("1. Cấp phép sử dụng", "<p>Chúng tôi cấp cho bạn quyền sử dụng Phần mềm theo gói bạn chọn, mang tính <strong>không độc quyền</strong>, không chuyển nhượng và có thể bị thu hồi nếu bạn vi phạm Điều khoản này. Phần mềm được cấp phép chứ không bán. Quyền sở hữu trí tuệ đối với Phần mềm thuộc Chúng tôi và các bên cấp phép. Các thành phần nguồn mở được áp dụng theo giấy phép riêng, xem <a href=\"/open-source.html\">Thông báo mã nguồn mở</a>.</p>")
        s += sec("2. Hành vi không được phép", "<p>Bạn không được:</p>" + ul([
            "bẻ khoá, vượt qua hoặc vô hiệu hoá cơ chế kích hoạt, giới hạn gói hay bảo vệ bản quyền của Phần mềm;",
            "dịch ngược, tháo rã, giải mã Phần mềm, trừ phạm vi mà pháp luật cho phép rõ ràng;",
            "chia sẻ, bán, cho thuê, cho mượn hoặc phát tán mã kích hoạt hay quyền sử dụng cho người khác ngoài phạm vi gói đã chọn;",
            "dùng Phần mềm vào mục đích vi phạm pháp luật."]))
        s += sec("3. Gói miễn phí và giới hạn sử dụng", ul([
            "<strong>Bản miễn phí là bản beta, dành cho cá nhân:</strong> học tập, dùng riêng và làm nghề của chính mình, kể cả nhận vẽ có trả tiền cho người khác hoặc cho công ty khi bạn là người nhận khoán, không phải nhân viên ở đó.",
            "<strong>Công ty, cơ quan, tổ chức</strong> dùng Phần mềm cho công việc của mình, kể cả khi nhân viên làm việc đó trên máy riêng, thì cần giấy phép. Được dùng thử bản miễn phí trước khi mua; hiện chưa mở bán giấy phép, cần dùng lâu dài thì hãy liên hệ chúng tôi qua biểu mẫu ở mục Góp ý và liên hệ. Hộ kinh doanh chỉ có một người làm được tính là cá nhân.",
            "Bản in và bản xuất PDF từ bản miễn phí có viền xung quanh ghi chú nội dung này; bạn không được cắt, che hoặc xoá viền đó. Viền của phiên bản 1.0.8 trở về trước còn in câu cũ; quyền sử dụng của bạn theo Điều khoản này.",
            "<strong>Bản miễn phí:</strong> mở, sửa và lưu tệp không giới hạn; in/xuất PDF tối đa <strong data-cfg=\"freePrintLimit\" data-cfg-format=\"number\">1.000</strong> trang bản vẽ (mỗi trang in ra hoặc xuất ra tính là một, bất kể khổ giấy hay định dạng). Khi đạt giới hạn, phần mềm yêu cầu nhập mã kích hoạt (key) để tiếp tục in/xuất PDF; điều kiện cấp mã được công bố riêng. Số trang được đếm theo từng máy.",
            "Chúng tôi có thể thay đổi quy định và giới hạn của gói miễn phí, và sẽ báo trước trên website hoặc qua email đã đăng ký, trước ít nhất 30 ngày.",
            "<strong>Trợ lý AI</strong> là tuỳ chọn: bạn nhập khoá API của nhà cung cấp AI (Claude của Anthropic) và tự chịu chi phí sử dụng khoá đó theo điều khoản của nhà cung cấp. Bạn không được chia sẻ khoá của mình cho người khác thông qua phần mềm.",
            "Một số tính năng nâng cao có thể cần mã kích hoạt; điều kiện được công bố riêng.",
            "Chúng tôi có thể bổ sung các gói trả phí trong tương lai. Giá, điều kiện và quy định thanh toán sẽ được công bố trước khi bán. Việc để lại email chỉ để nhận thông báo, không phải cam kết mua hay cam kết bán."]))
        s += sec("4. Phần mềm “nguyên trạng” và trách nhiệm chuyên môn", "<p>Phần mềm được cung cấp “nguyên trạng” và “như hiện có”, trong phạm vi pháp luật cho phép. TCD CAD là <strong>công cụ hỗ trợ</strong>. Người hành nghề tự chịu trách nhiệm kiểm tra bản vẽ, kích thước, kết cấu, khối lượng và mọi kết quả do Phần mềm tạo ra (kể cả các chức năng xử lý tự động và trợ lý AI) trước khi dùng để thi công hoặc ra quyết định.</p>")
        s += sec("5. Giới hạn trách nhiệm", "<p><strong>Đối với khách hàng là doanh nghiệp, tổ chức:</strong> trong phạm vi pháp luật cho phép, tổng trách nhiệm bồi thường của Chúng tôi không vượt quá số tiền bạn đã thanh toán cho Chúng tôi trong 12 tháng gần nhất trước sự việc gây thiệt hại, và Chúng tôi không chịu trách nhiệm về thiệt hại gián tiếp, mất lợi nhuận hay mất dữ liệu.</p><p><strong>Đối với người tiêu dùng:</strong> mục này <strong>không áp dụng</strong> với bạn; quyền của bạn theo Luật Bảo vệ quyền lợi người tiêu dùng 2023 và pháp luật liên quan được giữ nguyên.</p>")
        s += sec("6. Hoàn tiền", ul([
            "Đối với người tiêu dùng: việc đổi, trả, hoàn tiền thực hiện theo quy định của pháp luật.",
            "Hiện chưa có gói trả phí. Khi bán, chính sách hoàn tiền sẽ được công bố cùng điều kiện bán, gồm việc hoàn lại khoản đã trả cho kỳ sử dụng bị ảnh hưởng nếu Phần mềm có lỗi kỹ thuật nghiêm trọng mà Chúng tôi không khắc phục được trong vòng <strong>7 ngày</strong> kể từ khi nhận được thông báo lỗi của bạn."]))
        s += sec("7. Dữ liệu cá nhân", "<p>Việc xử lý dữ liệu cá nhân được nêu tại <a href=\"/privacy.html\">Chính sách quyền riêng tư</a>.</p><p>Khi bạn tải bộ cài từ website, Chúng tôi ghi lại thời điểm tải, vị trí ước lượng (quốc gia, tỉnh/thành phố) và trang web đã dẫn bạn tới để thống kê và phân tích; không lưu địa chỉ IP.</p>")
        s += sec("8. Chấm dứt", "<p>Bạn có thể gỡ cài đặt Phần mềm bất cứ lúc nào. Chúng tôi có thể thu hồi quyền sử dụng nếu bạn vi phạm Điều khoản này, sau khi thông báo hợp lý trừ trường hợp vi phạm nghiêm trọng.</p>")
        s += sec("9. Nhãn hiệu", "<p>AutoCAD và DWG là nhãn hiệu của Autodesk, Inc. TCD CAD không liên quan tới Autodesk.</p>")
        s += sec("10. Thay đổi Điều khoản", "<p>Chúng tôi có thể cập nhật Điều khoản và đăng bản mới trên website, nêu ngày cập nhật. Thay đổi quan trọng sẽ được báo trước. Việc tiếp tục sử dụng sau ngày có hiệu lực nghĩa là bạn chấp nhận bản mới, nhưng không làm mất các quyền mà pháp luật dành cho người tiêu dùng.</p>")
        s += sec("11. Luật áp dụng và giải quyết tranh chấp", "<p>Điều khoản này tuân theo pháp luật Việt Nam. Các bên ưu tiên thương lượng. Nếu không thương lượng được, tranh chấp được giải quyết tại toà án có thẩm quyền nơi công ty đặt trụ sở. Người tiêu dùng vẫn giữ các quyền khởi kiện, khiếu nại theo quy định của pháp luật.</p>")
        s += sec("12. Liên hệ", f"<p>{CO}<br>{MAIL}<br>Tên pháp nhân đầy đủ, mã số thuế và địa chỉ trụ sở sẽ được công bố trên website khi có.</p>")
        return page(lang, "terms.html", "Điều khoản sử dụng", intro, s, "Điều khoản sử dụng phần mềm TCD CAD.")
    intro = f"<p>These terms apply when you download, install or use the TCD CAD software (the “Software”) and the tcdcad.com website provided by {CO} (“we”). By downloading or using the Software you agree to these terms.</p>"
    s = ""
    s += sec("1. Licence", "<p>We grant you a <strong>non-exclusive</strong>, non-transferable right to use the Software under the plan you choose, revocable if you breach these terms. The Software is licensed, not sold. Intellectual property in the Software belongs to us and our licensors. Open-source components are governed by their own licences; see <a href=\"/en/open-source.html\">Open-source notices</a>.</p>")
    s += sec("2. Prohibited conduct", "<p>You must not:</p>" + ul([
        "crack, bypass or disable the activation mechanism, plan limits or copy protection;",
        "reverse-engineer, decompile or disassemble the Software, except to the extent the law expressly permits;",
        "share, sell, rent, lend or distribute activation keys or usage rights to others beyond the plan you chose;",
        "use the Software for unlawful purposes."]))
    s += sec("3. Free edition and usage limits", ul([
        "<strong>The free edition is a beta for individuals:</strong> for study, for personal use and for your own trade, including paid drawing work for other people or for companies when you do it as a freelancer and not as their employee.",
        "<strong>Companies, agencies and other organisations</strong> need a licence to use the Software in their work, also when an employee does that work on a computer of their own. They may try the free edition before buying; licences are not on sale yet, so for lasting use please contact us through the form in the Feedback and contact section. A household business run by one person counts as an individual.",
        "Prints and PDF exports from the free edition carry a border around the page stating this; you must not crop, cover or remove it. The border of version 1.0.8 and earlier still prints the old sentence; your right of use follows these terms.",
        "<strong>Free edition:</strong> unlimited open, edit and save; print/PDF export is capped at <strong data-cfg=\"freePrintLimit\" data-cfg-format=\"number\">1,000</strong> drawing pages (each page printed or exported counts as one, whatever the paper size or format). When the limit is reached the software asks for an activation code (key) to continue printing/exporting PDFs; conditions for obtaining a code are published separately. Pages are counted per machine.",
        "We may change the rules and limits of the free edition and will give at least 30 days’ notice on the website or by registered email.",
        "<strong>The AI assistant</strong> is optional: you enter an API key from the AI provider (Anthropic’s Claude) and bear the cost of using that key under the provider’s terms. You must not share your key with others through the software.",
        "Some advanced features may require an activation code; conditions are published separately.",
        "We may add paid plans in the future. Prices, conditions and payment rules will be published before sale. Leaving your email is only to receive notices and is not a commitment to buy or to sell."]))
    s += sec("4. “As is” and professional responsibility", "<p>To the extent permitted by law, the Software is provided “as is” and “as available”. TCD CAD is a <strong>support tool</strong>. Practitioners are responsible for checking drawings, dimensions, structure, quantities and every result produced by the Software (including automated processing functions and the AI assistant) before using it for construction or decisions.</p>")
    s += sec("5. Limitation of liability", "<p><strong>For business and organisation customers:</strong> to the extent permitted by law, our total liability is limited to the amount you paid us in the 12 months before the event giving rise to the claim, and we are not liable for indirect loss, lost profit or lost data.</p><p><strong>For consumers:</strong> this section <strong>does not apply</strong> to you; your rights under Vietnam’s 2023 Law on Protection of Consumer Rights and related law remain unchanged.</p>")
    s += sec("6. Refunds", ul([
        "For consumers: exchanges, returns and refunds follow applicable law.",
        "There is currently no paid plan. When sales begin, the refund policy will be published with the terms of sale, including refunding what you paid for the affected period if the Software has a serious technical defect that we cannot fix within <strong>7 days</strong> of receiving your report."]))
    s += sec("7. Personal data", "<p>Personal-data handling is described in the <a href=\"/en/privacy.html\">Privacy Policy</a>.</p><p>When you download the installer from the website we record the time, an estimated location (country, city/province) and the website that led you here, for statistics and analysis; we do not store your IP address.</p>")
    s += sec("8. Termination", "<p>You may uninstall the Software at any time. We may revoke your right to use it if you breach these terms, after reasonable notice except for serious breaches.</p>")
    s += sec("9. Trademarks", "<p>AutoCAD and DWG are trademarks of Autodesk, Inc. TCD CAD is not affiliated with Autodesk.</p>")
    s += sec("10. Changes to these terms", "<p>We may update these terms and publish the new version on the website with its date. Important changes will be announced in advance. Continuing to use the Software after the effective date means you accept the new version, without affecting consumer rights granted by law.</p>")
    s += sec("11. Governing law and disputes", "<p>These terms are governed by the laws of Vietnam. The parties will first try to negotiate. Failing that, disputes will be resolved by the competent court where the company has its registered office. Consumers keep their statutory rights to sue and to complain.</p>")
    s += sec("12. Contact", f"<p>{CO}<br>{MAIL}<br>The full legal name, tax code and registered address will be published on the website when available.</p>")
    return page(lang, "terms.html", "Terms of Use", intro, s, "Terms of Use for the TCD CAD software .")


# ---------------------------------------------------------------- PRIVACY
def privacy(lang):
    global MAIL
    MAIL = FORM[lang]
    if lang == "vi":
        intro = f"<p>Chính sách này giải thích cách {CO} (“Chúng tôi”) xử lý dữ liệu cá nhân khi bạn dùng website tcdcad.com và phần mềm TCD CAD, theo Nghị định 13/2023/NĐ-CP về bảo vệ dữ liệu cá nhân.</p>"
        s = ""
        s += sec("1. Nguyên tắc chính", ul([
            "<strong>Bản vẽ được xử lý trên máy của bạn.</strong> Chúng tôi không tải bản vẽ lên máy chủ, trừ khi chính bạn bấm gửi góp ý/báo lỗi.",
            "Chúng tôi <strong>không bán</strong> dữ liệu cá nhân.",
            "Website không dùng cookie theo dõi và không dùng công cụ phân tích của bên thứ ba."]))
        rows = [
            ("Website", "Lựa chọn ngôn ngữ (lưu trong trình duyệt của bạn, không gửi cho chúng tôi). Nhà cung cấp hạ tầng (Cloudflare) có thể ghi nhật ký kỹ thuật như địa chỉ IP, thời gian truy cập.", "Hiển thị đúng ngôn ngữ; vận hành và bảo mật website.", "Theo nhật ký của nhà cung cấp hạ tầng."),
            ("Đếm lượt xem trang", "Trang được mở, ngày, ngôn ngữ, quốc gia ước lượng từ kết nối, loại máy (điện thoại hay máy tính), tên trang web đã dẫn bạn tới (nhớ tạm trong phiên trình duyệt). Máy chủ chỉ cộng số đếm. Không lưu địa chỉ IP, cookie hay mã nhận ra máy.", "Biết trang nào được xem nhiều để cải thiện website.", "Lưu lâu dài dưới dạng số đếm; không gắn với người xem."),
            ("Tải bộ cài trên website", "Ngày giờ tải, phiên bản, ngôn ngữ trang; quốc gia, tỉnh/thành phố ước lượng từ kết nối (từ 04/12/2026); tên trang web đã dẫn bạn tới (nhớ tạm trong phiên trình duyệt). Không lưu địa chỉ IP, cookie hay thông tin máy.", "Đếm và phân tích lượt tải để cải thiện phần mềm và việc giới thiệu.", "Lưu lâu dài để phân tích; không gắn với danh tính người tải."),
            ("Phần mềm tự kiểm tra và tải bản mới", "Phiên bản và gói (Free, Full) đang dùng. Bản 1.0.7 trở về trước gửi kèm mã máy dạng băm; máy chủ không lưu mã này, từ bản 1.0.8 không gửi nữa. Máy chủ chỉ cộng số đếm theo ngày, phiên bản và gói: số lượt hỏi, số máy hỏi lần đầu trong ngày, số máy vừa cài xong bản mới; từ bản 1.0.9 thêm số máy hỏi lần đầu trong tuần, trong tháng, số máy mới dùng, số máy mở phần mềm từ 8 ngày trong 30 ngày. Máy tự nhớ những ngày đã mở và chỉ gửi câu trả lời có hay không, không gửi gì để nhận ra máy. Bản cập nhật tải từ dl.tcdcad.com; nhà cung cấp hạ tầng (Cloudflare) có thể ghi nhật ký kỹ thuật như địa chỉ IP, thời gian tải.", "Báo và cài bản mới; đếm số máy đang dùng, dùng thường xuyên và đã cập nhật từng phiên bản.", "Số đếm lưu lâu dài, không gắn với máy hay người dùng; nhật ký kỹ thuật theo nhà cung cấp hạ tầng."),
            ("Đăng ký email (Báo tôi khi mở bán / có bản tải)", "Email, gói quan tâm, ngôn ngữ, việc bạn đã tick đồng ý, thời gian, mã băm của địa chỉ IP (để chống spam).", "Gửi mã, thông báo về phần mềm và gói.", "Đến khi bạn huỷ đăng ký hoặc rút đồng ý."),
            ("Xác nhận không phải máy tự động (Cloudflare Turnstile)", "Tín hiệu trình duyệt do Cloudflare xử lý theo chính sách của họ.", "Chống spam.", "Do Cloudflare quy định."),
            ("Gửi góp ý/báo lỗi trong phần mềm (chỉ khi bạn bấm gửi)", "Ảnh chụp màn hình, bản sao bản vẽ, nhật ký lỗi, nội dung bạn viết.", "Chỉ để tìm và sửa lỗi.", "Xoá tối đa sau 12 tháng."),
            ("Kích hoạt phần mềm", "Mã kích hoạt, mã máy dạng băm, tên máy tính, phiên bản phần mềm.", "Kiểm tra bản quyền và gói sử dụng.", "Trong thời gian bạn còn sử dụng và theo quy định pháp luật."),
            ("Đặt mua và thanh toán", "Email, tên công ty hoặc người mua và điện thoại (nếu bạn điền), gói, số tiền, mã đơn, ngôn ngữ trang, thời gian đặt; mã băm của địa chỉ IP (chống spam, giữ tối đa 1 ngày); thông tin xuất hoá đơn nếu bạn gửi qua email hoặc điện thoại; thông tin giao dịch chuyển khoản vào tài khoản công ty do ngân hàng và dịch vụ báo có gửi cho chúng tôi (số tiền, nội dung và mô tả chuyển khoản, thường có tên người chuyển và ngân hàng, mã giao dịch, thời gian).", "Ghi đơn, đối chiếu tiền về, gửi mã kích hoạt, xuất hoá đơn, hoàn tiền, hỗ trợ.", "Đơn đã thanh toán: theo thời hạn lưu chứng từ kế toán do pháp luật quy định. Đơn không thanh toán: tối đa 12 tháng."),
            ("Biểu mẫu góp ý/liên hệ trên website", "Nội dung bạn viết, loại phản hồi, email (nếu bạn điền), ngôn ngữ, thời gian, mã băm của địa chỉ IP (chống spam).", "Xử lý góp ý, báo lỗi, yêu cầu về dữ liệu cá nhân.", "Đến khi xử lý xong và tối đa 12 tháng."),
            ("Trợ lý AI (chỉ khi bạn bật và nhập khoá API của bạn)", "Câu hỏi và nội dung bạn chọn gửi được gửi từ máy bạn trực tiếp tới nhà cung cấp AI (Claude của Anthropic) bằng khoá của bạn. Chúng tôi không nhận nội dung này.", "Tạo câu trả lời cho bạn.", "Theo chính sách của nhà cung cấp AI. Đừng nhập thông tin nhạy cảm. Khoá API của bạn lưu trên máy bạn."),
        ]
        tbl = '<div class="tablewrap"><table><thead><tr><th>Trường hợp</th><th>Dữ liệu</th><th>Mục đích</th><th>Thời gian lưu</th></tr></thead><tbody>' + "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in rows) + "</tbody></table></div>"
        s += sec("2. Dữ liệu chúng tôi xử lý", tbl)
        s += sec("3. Căn cứ xử lý", "<p>Sự đồng ý của bạn (ví dụ khi tick đồng ý nhận thông báo, bật trợ lý AI, bấm gửi báo lỗi) và việc thực hiện dịch vụ bạn yêu cầu (kích hoạt, hỗ trợ); khi bạn đặt mua: thực hiện hợp đồng mua bán và nghĩa vụ kế toán, thuế theo pháp luật.</p>")
        s += sec("4. Chia sẻ và chuyển dữ liệu", "<p>Chúng tôi chỉ chia sẻ dữ liệu với: nhà cung cấp hạ tầng (Cloudflare) để vận hành website và lưu danh sách email; Google, nơi chạy máy chủ bản quyền và lưu sổ đơn hàng, kích hoạt; dịch vụ báo có của ngân hàng (SePay) để biết tiền đã về; dịch vụ tạo mã QR VietQR: khi bạn đặt mua, trình duyệt của bạn tải ảnh mã QR từ VietQR kèm số tài khoản công ty, số tiền và mã đơn (không kèm email, tên, điện thoại của bạn); nhà cung cấp AI khi bạn bật trợ lý AI; cơ quan nhà nước có thẩm quyền khi pháp luật yêu cầu. Một số nhà cung cấp có thể xử lý dữ liệu ngoài lãnh thổ Việt Nam; việc chuyển dữ liệu ra nước ngoài (nếu có) được thực hiện theo quy định của pháp luật.</p>")
        s += sec("5. Quyền của bạn", "<p>Theo Nghị định 13/2023/NĐ-CP, bạn có quyền: được biết, đồng ý hoặc không đồng ý, <strong>xem</strong>, <strong>sửa</strong>, <strong>xoá</strong> dữ liệu, hạn chế xử lý, phản đối xử lý, <strong>rút lại sự đồng ý</strong>, khiếu nại và yêu cầu bồi thường theo pháp luật. Để thực hiện, hãy gửi yêu cầu qua " + MAIL + " (chọn loại “Yêu cầu về dữ liệu cá nhân”), nêu rõ email/mã máy liên quan. Chúng tôi sẽ phản hồi trong thời hạn pháp luật quy định.</p>")
        s += sec("6. Huỷ nhận email", "<p>Bạn có thể huỷ bất cứ lúc nào bằng cách gửi yêu cầu qua biểu mẫu liên hệ; chúng tôi sẽ xoá email của bạn khỏi danh sách.</p>")
        s += sec("7. Bảo mật", "<p>Chúng tôi dùng các biện pháp kỹ thuật hợp lý để bảo vệ dữ liệu (kết nối HTTPS, hạn chế người truy cập danh sách email, địa chỉ IP chỉ lưu dạng băm). Không có hệ thống nào an toàn tuyệt đối; nếu xảy ra sự cố, Chúng tôi sẽ thông báo theo quy định pháp luật.</p>")
        s += sec("8. Trẻ em", "<p>Dịch vụ không hướng tới trẻ em dưới 16 tuổi. Nếu bạn là phụ huynh và cho rằng con bạn đã gửi dữ liệu cho chúng tôi, hãy liên hệ để được xoá.</p>")
        s += sec("9. Thay đổi chính sách", "<p>Chúng tôi sẽ đăng bản mới kèm ngày cập nhật. Thay đổi quan trọng sẽ được báo trước.</p>")
        s += sec("10. Liên hệ", f"<p>{CO}<br>{MAIL}</p>")
        return page(lang, "privacy.html", "Chính sách quyền riêng tư", intro, s, "Chính sách quyền riêng tư của TCD CAD theo Nghị định 13/2023/NĐ-CP .", upd=UPD_PRIVACY)
    intro = f"<p>This policy explains how {CO} (“we”) handles personal data when you use tcdcad.com and the TCD CAD software, in line with Vietnam’s Decree 13/2023/ND-CP on personal data protection.</p>"
    s = ""
    s += sec("1. Key principles", ul([
        "<strong>Drawings are processed on your own computer.</strong> We do not upload drawings to a server unless you press the feedback/bug-report button yourself.",
        "We <strong>do not sell</strong> personal data.",
        "The website uses no tracking cookies and no third-party analytics."]))
    rows = [
        ("Website", "Your language choice (stored in your browser and not sent to us). Our infrastructure provider (Cloudflare) may keep technical logs such as IP address and access time.", "Show the right language; run and secure the website.", "Per the infrastructure provider’s logs."),
        ("Page view counts", "The page opened, the date, language, country estimated from the connection, device type (phone or computer), and the name of the website that led you here (kept for the browser session). The server only adds to counts. No IP address, cookie or device identifier is stored.", "See which pages are viewed most, to improve the website.", "Kept long term as counts only; not linked to visitors."),
        ("Installer download on the website", "Date and time, version, page language; country and city/province estimated from the connection (from 4 December 2026); the name of the website that led you here (kept for the browser session). No IP address, cookie or device information is stored.", "Count and analyse downloads to improve the software and how we present it.", "Kept long term for analysis; not linked to your identity."),
        ("Automatic check for and download of new versions", "The version and plan (Free, Full) in use. Version 1.0.7 and earlier also send a hashed machine ID, which the server does not store; from version 1.0.8 it is no longer sent. The server only adds to daily counts per version and plan: number of checks, number of computers checking for the first time that day, number of computers that have just installed a new version; from version 1.0.9 also the number of computers checking for the first time that week or month, of new computers, and of computers that opened the software on 8 or more of the last 30 days. Each computer remembers the days itself, sends only yes or no, and sends nothing that identifies it. Updates are downloaded from dl.tcdcad.com; our infrastructure provider (Cloudflare) may keep technical logs such as IP address and download time.", "Tell you about and install new versions; count how many computers use, regularly use and have updated each version.", "Counts are kept long term and are not linked to any computer or person; technical logs per the infrastructure provider."),
        ("Email sign-up (notify me when on sale / available)", "Email, plan of interest, language, that you ticked consent, time, and a hash of your IP address (anti-spam).", "Send keys and notices about the software and plans.", "Until you unsubscribe or withdraw consent."),
        ("Human check (Cloudflare Turnstile)", "Browser signals processed by Cloudflare under its own policy.", "Spam prevention.", "Set by Cloudflare."),
        ("Feedback/bug report in the software (only when you press send)", "Screenshots, a copy of the drawing, error logs, what you write.", "Only to find and fix bugs.", "Deleted after 12 months at most."),
        ("Software activation", "Activation code, hashed machine ID, computer name, software version.", "Check licence and plan.", "While you use the software and as law requires."),
        ("Ordering and payment", "Email, company or buyer name and phone (if you give them), plan, amount, order code, page language, order time; a hash of your IP address (anti-spam, kept for at most 1 day); invoice details if you send them by email or phone; details of the bank transfer into the company account sent to us by the bank and the payment notification service (amount, transfer description and narrative, which usually include the sender name and bank, transaction ID, time).", "Record the order, match the payment, send the activation code, issue the invoice, handle refunds and support.", "Paid orders: for the retention period for accounting records set by law. Unpaid orders: at most 12 months."),
        ("Feedback/contact form on the website", "What you write, the type of feedback, email (if you give it), language, time, and a hash of your IP address (anti-spam).", "Handle feedback, bug reports and personal data requests.", "Until handled and at most 12 months."),
        ("AI assistant (only if you turn it on and enter your API key)", "The questions and content you choose to send go from your computer directly to the AI provider (Anthropic’s Claude) using your key. We do not receive this content.", "Produce an answer for you.", "Per the AI provider’s policy. Do not enter sensitive information. Your API key is stored on your computer."),
    ]
    tbl = '<div class="tablewrap"><table><thead><tr><th>Situation</th><th>Data</th><th>Purpose</th><th>Retention</th></tr></thead><tbody>' + "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in rows) + "</tbody></table></div>"
    s += sec("2. Data we process", tbl)
    s += sec("3. Legal basis", "<p>Your consent (for example ticking the consent box, turning on the AI assistant, pressing send on a bug report) and performing the service you request (activation, support); when you order: performing the sales contract and our accounting and tax obligations under the law.</p>")
    s += sec("4. Sharing and transfers", "<p>We share data only with: our infrastructure provider (Cloudflare) to run the website and store the email list; Google, where the licence server runs and the order and activation records are kept; the bank payment notification service (SePay) so we know a payment has arrived; the VietQR QR-code service: when you order, your browser loads the QR image from VietQR with the company account number, the amount and the order code (not your email, name or phone); the AI provider if you turn on the AI assistant; and competent authorities when the law requires. Some providers may process data outside Vietnam; any cross-border transfer is carried out as the law requires.</p>")
    s += sec("5. Your rights", "<p>Under Decree 13/2023/ND-CP you may: be informed, give or refuse consent, <strong>access</strong>, <strong>correct</strong> and <strong>delete</strong> your data, restrict or object to processing, <strong>withdraw consent</strong>, complain and claim damages as the law provides. To exercise them, send a request through the " + MAIL + " (choose “Personal data request”) stating the relevant email or machine ID. We will respond within the time limit set by law.</p>")
    s += sec("6. Unsubscribing", "<p>You can unsubscribe at any time through the contact form; we will remove your email from the list.</p>")
    s += sec("7. Security", "<p>We use reasonable technical measures (HTTPS, restricted access to the email list, IP addresses stored only as hashes). No system is perfectly secure; if an incident occurs we will notify as the law requires.</p>")
    s += sec("8. Children", "<p>The service is not directed to children under 16. If you are a parent and believe your child has sent us data, contact us for deletion.</p>")
    s += sec("9. Changes", "<p>We will publish new versions with their date. Important changes will be announced in advance.</p>")
    s += sec("10. Contact", f"<p>{CO}<br>{MAIL}</p>")
    return page(lang, "privacy.html", "Privacy Policy", intro, s, "TCD CAD Privacy Policy under Decree 13/2023/ND-CP .", upd=UPD_PRIVACY)


# ---------------------------------------------------------------- OPEN SOURCE
def oss(lang):
    global MAIL
    MAIL = FORM[lang]
    link = '<a data-cfg-href="openSourceLink"><span>' + ('tải gói mã nguồn acadrust-tcd-1.0.0.zip' if lang == 'vi' else 'download acadrust-tcd-1.0.0.zip') + '</span></a>'
    if lang == "vi":
        intro = "<p>TCD CAD sử dụng phần mềm nguồn mở. Chúng tôi trân trọng các tác giả và tuân thủ giấy phép của từng thành phần.</p>"
        rows = [("CADCraft", "MIT hoặc Apache-2.0", "Theo giấy phép, kèm thông báo bản quyền trong thư mục <span class=\"code\">licenses</span> của bộ cài."),
                ("acadrust", "MPL-2.0", f"Mã nguồn các tệp đã sửa của thành phần này được công bố tại: {link}")]
        tbl = '<div class="tablewrap"><table><thead><tr><th>Thành phần</th><th>Giấy phép</th><th>Ghi chú</th></tr></thead><tbody>' + "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in rows) + "</tbody></table></div>"
        s = sec("Thành phần chính", tbl)
        s += sec("Danh sách đầy đủ", "<p>Danh sách đầy đủ các thành phần nguồn mở và văn bản giấy phép nằm trong thư mục <span class=\"code\">licenses</span> của bộ cài TCD CAD.</p>")
        s += sec("Website", "<p>Phông chữ Be Vietnam Pro của website này được dùng theo giấy phép SIL Open Font License 1.1 (<a href=\"/assets/fonts/OFL.txt\">xem văn bản</a>).</p>")
        s += sec("Liên hệ", f"<p>Cần mã nguồn hoặc có câu hỏi về giấy phép, liên hệ qua {MAIL}.</p>")
        return page(lang, "open-source.html", "Thông báo mã nguồn mở", intro, s, "Thông báo về các thành phần mã nguồn mở được TCD CAD sử dụng.")
    intro = "<p>TCD CAD uses open-source software. We respect the authors and comply with each component’s licence.</p>"
    rows = [("CADCraft", "MIT or Apache-2.0", "Per licence, with copyright notices in the <span class=\"code\">licenses</span> folder of the installer."),
            ("acadrust", "MPL-2.0", f"Source code of the modified files of this component is published at: {link}")]
    tbl = '<div class="tablewrap"><table><thead><tr><th>Component</th><th>Licence</th><th>Notes</th></tr></thead><tbody>' + "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in rows) + "</tbody></table></div>"
    s = sec("Main components", tbl)
    s += sec("Full list", "<p>The full list of open-source components and licence texts is in the <span class=\"code\">licenses</span> folder of the TCD CAD installer.</p>")
    s += sec("This website", "<p>The Be Vietnam Pro font on this website is used under the SIL Open Font License 1.1 (<a href=\"/assets/fonts/OFL.txt\">see the text</a>).</p>")
    s += sec("Contact", f"<p>For source code or licence questions, use the {MAIL}.</p>")
    return page(lang, "open-source.html", "Open-source notices", intro, s, "Notices about the open-source components used by TCD CAD.")


# ---------------------------------------------------------------- CHANGELOG
def changelog(lang):
    t = {"vi": ("Nhật ký cập nhật", "Các thay đổi theo từng phiên bản, mới nhất ở trên.", "Đang tải…", "Nhật ký cập nhật phần mềm TCD CAD theo phiên bản và ngày phát hành."),
         "en": ("Changelog", "Changes by version, newest first.", "Loading…", "TCD CAD changelog by version and release date.")}[lang]
    body = f"""<div class="page-head"><div class="wrap"><h1>{t[0]}</h1><p class="muted">{t[1]}</p></div></div>
<div class="wrap"><div class="prose" id="changelog" aria-live="polite"><p>{t[2]}</p></div></div>"""
    return shell(lang, "changelog.html", f"{t[0]} – TCD CAD", t[3], body)


def notfound():
    body = """<div class="wrap"><div class="prose center">
  <h1>404</h1>
  <p class="lead">Không tìm thấy trang này. / Page not found.</p>
  <p><a class="btn" href="/">Về trang chủ</a> <a class="btn btn-ghost-dark" href="/en/">Back to home (EN)</a></p>
</div></div>"""
    html = shell("vi", "", "404 – TCD CAD", "Không tìm thấy trang / Page not found.", body, robots="noindex")
    html = html.replace('<html lang="vi">', '<html lang="vi" data-nolangswitch>')
    # trang 404 dùng chung cho cả hai ngôn ngữ: bỏ canonical/hreflang
    import re
    html = re.sub(r'<link rel="canonical"[^\n]*\n', '', html)
    html = re.sub(r'<link rel="alternate" hreflang[^\n]*\n', '', html)
    return html


if __name__ == "__main__":
    for lg in ("vi", "en"):
        p = prefix(lg)
        write(f"{p[1:]}/terms.html".lstrip("/"), terms(lg))
        write(f"{p[1:]}/privacy.html".lstrip("/"), privacy(lg))
        write(f"{p[1:]}/open-source.html".lstrip("/"), oss(lg))
        write(f"{p[1:]}/changelog.html".lstrip("/"), changelog(lg))
    write("404.html", notfound())
