from common import *


def ol(items): return "<ol>" + "".join(f"<li>{i}</li>" for i in items) + "</ol>"
def li(items): return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def table(head, rows):
    h = "".join(f"<th>{x}</th>" for x in head)
    r = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>" for row in rows)
    return f'<div class="tablewrap"><table><thead><tr>{h}</tr></thead><tbody>{r}</tbody></table></div>'


A = {
"vi": dict(
    title="Hướng dẫn Trợ lý AI – TCD CAD",
    desc="Cách dùng Trợ lý AI trong TCD CAD: nhập khoá Claude, chọn mô hình, viết yêu cầu, xem dự toán chi phí, đặt hạn mức và hoàn tác.",
    h1="Hướng dẫn Trợ lý AI", lead="Từ nhập khoá đến yêu cầu đầu tiên, và cách giữ chi phí trong tầm kiểm soát.",
    secs=[
        ("1. Chuẩn bị khoá API Claude", "<p>Trợ lý AI cần một khoá API của nhà cung cấp AI (Claude). Bạn tự tạo khoá ở tài khoản của mình và nạp một khoản nhỏ để dùng; khoá và chi phí là của bạn. TCD CAD không bán khoá và không giữ khoá của bạn.</p>"
            + ol(["Mở TCD CAD, mở khung <strong>Trợ lý AI</strong> (phím F6).", "Bấm biểu tượng bánh răng ở đầu khung để mở phần cài đặt của trợ lý.", "Dán khoá API vào ô “Mã khoá Claude”. Khoá được mã hoá và chỉ lưu trên máy của bạn.", "Chọn mô hình và đặt hạn mức chi mỗi tháng (xem mục 2 và mục 4).", "Bấm “Lưu cài đặt”."]) + "<p>Không chia sẻ khoá cho người khác. Nếu nghi khoá bị lộ, hãy xoá khoá đó ở tài khoản nhà cung cấp rồi tạo khoá mới.</p>"),
        ("2. Chọn mô hình AI", "<p>Mô hình quyết định chất lượng và chi phí. Bạn đổi được bất cứ lúc nào trong cài đặt của trợ lý.</p>"
            + table(["Mô hình", "Phù hợp với"], [["Opus", "Giỏi nhất, hợp việc phức tạp hoặc nhiều bước. Chi phí cao nhất."], ["Sonnet", "Nhanh và rẻ hơn. Hợp câu hỏi và việc vừa phải."], ["Haiku", "Rẻ nhất. Hợp việc đơn giản, rõ ràng."], ["Tự động", "Phần mềm dùng mô hình nhẹ cho câu hỏi và mô hình mạnh cho việc vẽ, sửa."]])
            + "<p>Mô hình rẻ hơn có thể làm sai nhiều hơn ở việc phức tạp. Nếu kết quả chưa ổn, hãy thử mô hình mạnh hơn.</p>"),
        ("3. Viết yêu cầu", "<p>Gõ yêu cầu vào ô ở cuối khung rồi bấm Enter (Shift + Enter để xuống dòng). Nêu rõ <strong>kích thước, đơn vị, layer, vị trí</strong> nếu có. Chưa biết bắt đầu từ đâu thì bấm một gợi ý có sẵn.</p>"
            + table(["Bạn gõ", "Trợ lý làm"], [
                ["Vẽ phòng 4 x 5 m, tường dày 110", "Vẽ tường bao dày 110 quanh phòng 4000 x 5000 và đường sàn."],
                ["Thêm cửa đi rộng 900 ở tường dưới và cửa sổ rộng 1200 ở tường bên phải", "Vẽ ô cửa đi và cửa sổ trên layer riêng, ghi mã cửa."],
                ["Ghi kích thước bao quanh phòng", "Ghi kích thước tổng thể bốn cạnh."],
                ["Ghi tên phòng PHÒNG NGỦ vào giữa phòng, chữ cao 250", "Thêm chữ tên phòng ở giữa với chiều cao đã nêu."],
                ["Vẽ giường 1800 x 2000 và tủ quần áo 1200 x 600 trong phòng", "Vẽ hai món nội thất đúng kích thước, trên layer riêng."],
                ["Bản vẽ này có những gì?", "Đọc bản vẽ đang mở và liệt kê layer, đối tượng, kích thước, block."],
                ["Đếm block theo loại", "Đếm các block trong bản vẽ và báo số lượng từng loại."],
            ])
            + "<p><strong>Mẹo:</strong></p>" + li(["Chia việc lớn thành các bước nhỏ; mỗi bước kiểm tra xong rồi làm bước tiếp.", "Mở một bản vẽ lạ? Hỏi “Bản vẽ này có những gì?” trước khi nhờ sửa.", "Trợ lý đọc được tiếng Việt và tiếng Anh."])),
        ("4. Chi phí và hạn mức", li(["<strong>Dự toán trước khi chạy:</strong> mỗi yêu cầu hiện một dòng khoảng chi phí và mô hình đang dùng.", "<strong>Hỏi lại khi tốn kém:</strong> nếu dự toán lớn so với hạn mức tháng, phần mềm hỏi bạn có chạy tiếp không; bạn bấm “Thực hiện” hoặc “Hủy”.", "<strong>So với thực tế:</strong> xong việc, phần mềm hiện chi phí thực tế và độ chênh so với dự toán.", "<strong>Hạn mức hằng tháng:</strong> bạn đặt số tiền tối đa mỗi tháng (mặc định 300.000 đồng). Đầu khung luôn hiện số đã dùng so với hạn mức."]) + "<p>Số tiền hiển thị bằng đồng, quy đổi theo tỷ giá cài sẵn, chỉ để tham khảo. Số tiền thật theo hoá đơn của nhà cung cấp AI.</p>"),
        ("5. Hoàn tác và kiểm tra", "<p>Chưa đúng ý? Gõ <strong>hoàn tác</strong> hoặc bấm <strong>U</strong>. Trợ lý quay lại đúng bước vừa làm và báo phần còn lại; gõ tiếp nếu muốn lùi thêm. Bản vẽ vẫn có thể chỉnh tay bất cứ lúc nào.</p><p>Sau mỗi lần làm, hãy xem lại bản vẽ và lời trợ lý báo, nhất là kích thước và vị trí. Luôn giữ bản gốc và thử trên bản sao khi làm việc quan trọng.</p>"),
        ("6. Giới hạn cần biết", li(["AI có thể hiểu sai yêu cầu hoặc làm thiếu. Trợ lý là công cụ hỗ trợ, không thay người hành nghề.", "Kết quả chỉ để tham khảo; hãy kiểm tra bản vẽ, kích thước, kết cấu và khối lượng trước khi thi công.", "Nội dung bạn hỏi và thông tin về bản vẽ mà trợ lý cần để trả lời được gửi từ máy bạn tới nhà cung cấp AI bằng khoá của bạn, không qua máy chủ của chúng tôi. Đọc <a href=\"/privacy.html\">Chính sách quyền riêng tư</a>.", "Không dùng trợ lý với bản vẽ bạn không được phép gửi cho bên thứ ba."])),
        ("7. Gặp lỗi hoặc muốn góp ý", "<p>Bấm nút “Góp ý” ngay trong khung Trợ lý AI, hoặc dùng biểu mẫu ở mục <a href=\"/#contact\">Liên hệ</a>. Cho chúng tôi biết bạn đã gõ gì và trợ lý trả lời ra sao.</p>"),
    ]),
"en": dict(
    title="AI assistant guide – TCD CAD",
    desc="How to use the AI assistant in TCD CAD: enter your Claude key, choose a model, write requests, read the cost estimate, set a limit and undo.",
    h1="AI assistant guide", lead="From entering your key to your first request, and how to keep the cost under control.",
    secs=[
        ("1. Prepare your Claude API key", "<p>The AI assistant needs an API key from the AI provider (Claude). You create the key in your own account and add a small amount of credit; the key and the cost are yours. TCD CAD does not sell keys and does not keep your key.</p>"
            + ol(["Open TCD CAD and open the <strong>AI Assistant</strong> panel (F6).", "Press the gear icon at the top of the panel to open the assistant settings.", "Paste the API key into the “Claude API key” box. The key is encrypted and stored only on your computer.", "Choose a model and set a monthly spending limit (see sections 2 and 4).", "Press “Save Settings”."]) + "<p>Do not share your key. If you think it has leaked, delete it in your provider account and create a new one.</p>"),
        ("2. Choose the AI model", "<p>The model decides quality and cost. You can change it at any time in the assistant settings.</p>"
            + table(["Model", "Best for"], [["Opus", "The most capable; for complex or multi-step jobs. Highest cost."], ["Sonnet", "Fast and cheaper. For questions and moderate jobs."], ["Haiku", "Cheapest. For simple, clear jobs."], ["Automatic", "The software uses a light model for questions and a strong model for drawing and editing."]])
            + "<p>A cheaper model may get complex jobs wrong more often. If the result is not good enough, try a stronger model.</p>"),
        ("3. Write a request", "<p>Type your request in the box at the bottom of the panel and press Enter (Shift + Enter for a new line). Give <strong>sizes, units, layers and positions</strong> when you have them. Not sure where to start? Press a built-in suggestion.</p>"
            + table(["You type", "The assistant does"], [
                ["Draw a 4 x 5 m room with 110 mm walls", "Draws 110 mm walls around a 4000 x 5000 room, plus the floor outline."],
                ["Add a 900 mm door on the bottom wall and a 1200 mm window on the right wall", "Draws the door and window openings on their own layer with a code label."],
                ["Add overall dimensions around the room", "Adds overall dimensions on all four sides."],
                ["Write the room name BEDROOM in the middle of the room, text height 250", "Adds the room name text at the centre at the given height."],
                ["Draw a 1800 x 2000 bed and a 1200 x 600 wardrobe inside the room", "Draws both pieces of furniture at the exact sizes, on their own layer."],
                ["What is in this drawing?", "Reads the open drawing and lists layers, objects, size and blocks."],
                ["Count blocks by type", "Counts the blocks in the drawing and reports each type."],
            ])
            + "<p><strong>Tips:</strong></p>" + li(["Split big jobs into small steps; check each step before the next.", "Opened an unfamiliar drawing? Ask “What is in this drawing?” before asking for edits.", "The assistant understands Vietnamese and English."])),
        ("4. Cost and limit", li(["<strong>Estimate before it runs:</strong> every request shows a line with the approximate cost and the model in use.", "<strong>Asks again when costly:</strong> if the estimate is large compared with your monthly limit, the software asks whether to go ahead; you press “Proceed” or “Cancel”.", "<strong>Compared with the actual:</strong> when the job is done, the software shows the actual cost and how far it was from the estimate.", "<strong>Monthly limit:</strong> you set the most you want to spend each month (300,000 dong by default). The top of the panel always shows what you have used against the limit."]) + "<p>Amounts are shown in dong, converted at a built-in rate, for reference only. The real amount is on your AI provider's invoice.</p>"),
        ("5. Undo and check", "<p>Not what you wanted? Type <strong>undo</strong> or press <strong>U</strong>. The assistant goes back exactly one step and tells you what is left; type again to go back further. You can edit the drawing by hand at any time.</p><p>After each job, look at the drawing and at what the assistant reports, especially dimensions and positions. Always keep the original and try important work on a copy.</p>"),
        ("6. Limits to know", li(["The AI can misread a request or leave something out. The assistant is a support tool and does not replace a professional.", "Results are for reference; check drawings, dimensions, structure and quantities before construction.", "What you ask and the information about the drawing that the assistant needs to answer go from your computer to the AI provider using your own key, not through our servers. Read the <a href=\"/en/privacy.html\">Privacy Policy</a>.", "Do not use the assistant on drawings you are not allowed to send to a third party."])),
        ("7. Bugs or feedback", "<p>Press the “Feedback” button in the AI Assistant panel, or use the form in the <a href=\"/en/#contact\">Contact</a> section. Tell us what you typed and how the assistant answered.</p>"),
    ]),
}


def ai_page(lang):
    a = A[lang]
    secs = "".join(f"<h2>{h}</h2>\n{b}\n" for h, b in a["secs"])
    body = f"""<div class="page-head"><div class="wrap"><h1>{a['h1']}</h1><p class="muted">{a['lead']}</p></div></div>
<div class="wrap"><div class="prose">
{secs}</div></div>"""
    return shell(lang, "ai.html", a["title"], a["desc"], body)
