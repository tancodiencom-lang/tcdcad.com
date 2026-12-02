from common import *

def li(items): return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"
def ol(items): return "<ol>" + "".join(f"<li>{i}</li>" for i in items) + "</ol>"

CHECK = {
 "vi": "Kết quả chỉ để tham khảo. Hãy kiểm tra lại trước khi dùng cho thi công hoặc báo giá chính thức.",
 "en": "Results are for reference. Check them before using them for construction or a formal quotation.",
}

TOOLS = {
"in-hang-loat": {
 "vi": dict(
  title="In hàng loạt theo khung tên", desc="Hướng dẫn in hoặc xuất PDF hàng loạt theo khung tên trong TCD CAD bằng lệnh INKHUNG.",
  lead="In hoặc xuất PDF nhiều tờ trong một bản vẽ chỉ bằng một lần chạy, thay vì chọn khổ giấy và vùng in từng tờ.",
  secs=[
   ("Dùng khi nào", "<p>Một tệp bản vẽ chứa nhiều khung tên (nhiều tờ trên cùng không gian vẽ) và bạn cần in cả bộ hoặc xuất PDF cho khách.</p>"),
   ("Cách làm", ol(["Mở bản vẽ trong TCD CAD.", "Gõ lệnh <span class=\"code\">INKHUNG</span> và Enter.", "Phần mềm tự tìm mọi khung tên: block khung tên, hoặc hình chữ nhật nằm trên layer khung. Các tờ được đánh số và sắp xếp.", "Chọn đầu ra: <strong>một tệp PDF cho cả bộ</strong>, <strong>mỗi tờ một tệp PDF</strong>, hoặc ra máy in.", "Theo dõi thanh tiến độ “Tờ x/N”. Việc chạy nền nên bạn vẫn xem được bản vẽ."])),
   ("Lưu ý", li(["Phần mềm nhớ lựa chọn của lần in trước.", "Có thể chọn cả thư mục chứa nhiều bản vẽ.", "Nếu khung tên của bạn không được nhận ra, kiểm tra khung là block có tên rõ ràng hoặc hình chữ nhật nằm trên một layer riêng."])),
   ("Chưa có / cần biết", "<p>Hướng dẫn kèm ảnh chụp màn hình sẽ được bổ sung. " + CHECK["vi"] + "</p>"),
  ]),
 "en": dict(
  title="Batch printing by title block", desc="How to print or export PDFs in batch by title block in TCD CAD with the INKHUNG command.",
  lead="Print or export many sheets from one drawing in a single run, instead of setting paper size and print area for each sheet.",
  secs=[
   ("When to use it", "<p>One drawing file holds many title blocks (many sheets in the same drawing space) and you need to print the whole set or export PDFs for a client.</p>"),
   ("Steps", ol(["Open the drawing in TCD CAD.", "Type <span class=\"code\">INKHUNG</span> and press Enter.", "The software finds every title block: a title-block block, or a rectangle on the title-block layer. Sheets are numbered and sorted.", "Choose the output: <strong>one PDF for the whole set</strong>, <strong>one PDF per sheet</strong>, or a printer.", "Watch the “Sheet x/N” progress bar. It runs in the background so you can keep viewing the drawing."])),
   ("Notes", li(["The software remembers your previous choices.", "You can select a folder of drawings.", "If your title block is not detected, check that it is a clearly named block or a rectangle on a separate layer."])),
   ("Not yet / good to know", "<p>A guide with screenshots will be added. " + CHECK["en"] + "</p>"),
  ])},
"chuyen-ma-chu": {
 "vi": dict(
  title="Chuyển mã chữ TCVN3/VNI sang Unicode", desc="Hướng dẫn chuyển chữ tiếng Việt cũ (TCVN3, VNI) trong bản vẽ DWG sang Unicode bằng công cụ tcd_chuyenma.",
  lead="Đổi chữ tiếng Việt bị lỗi font trong bản vẽ cũ sang Unicode. Tệp gốc không bị sửa.",
  secs=[
   ("Dùng khi nào", "<p>Bản vẽ cũ hiện chữ tiếng Việt thành ký tự lạ vì dùng phông kiểu TCVN3 (như .VnTime) hoặc VNI.</p>"),
   ("Công cụ làm gì", li(["Đổi chữ trong TEXT, MTEXT, thuộc tính block và chữ ghi đè trên kích thước sang Unicode.", "Đổi kiểu chữ sang phông Unicode (Arial hoặc Times New Roman).", "Ghi kết quả vào thư mục mới, cùng tên tệp. <strong>Tệp gốc không bị sửa.</strong>", "Ghi báo cáo <span class=\"code\">bao_cao_chuyen_ma.txt</span>: số chữ đã đổi, kiểu chữ đã đổi phông, và những chỗ phần mềm phải đoán để bạn kiểm tra bằng mắt."])),
   ("Cách chạy (dòng lệnh)", "<p>Công cụ nằm trong thư mục <span class=\"code\">tcd</span> của phần mềm. Chạy:</p><p><span class=\"code\">tcd_chuyenma.exe &lt;tệp .dwg hoặc thư mục&gt; &lt;thư mục kết quả&gt;</span></p><p>Mở bản vẽ trong thư mục kết quả như bình thường và đọc báo cáo để biết chỗ cần kiểm tra.</p>"),
   ("Giới hạn", li(["Chỉ đổi chữ; không đổi tên layer hay tên block.", "Phông nét mảnh (SHX) được đổi sang TrueType nên dáng chữ khác bản gốc, chiều cao chữ giữ nguyên.", "Hiện chạy với tệp .dwg."])),
   ("Lưu ý", "<p>Hướng dẫn thao tác bằng chuột sẽ được bổ sung. " + CHECK["vi"] + "</p>"),
  ]),
 "en": dict(
  title="TCVN3/VNI to Unicode text conversion", desc="How to convert old Vietnamese text (TCVN3, VNI) in DWG drawings to Unicode with the tcd_chuyenma tool.",
  lead="Convert Vietnamese text with broken fonts in old drawings to Unicode. The original file is not modified.",
  secs=[
   ("When to use it", "<p>An old drawing shows strange characters instead of Vietnamese text because it uses TCVN3-style fonts (such as .VnTime) or VNI.</p>"),
   ("What the tool does", li(["Converts text in TEXT, MTEXT, block attributes and dimension overrides to Unicode.", "Changes text styles to a Unicode font (Arial or Times New Roman).", "Writes results to a new folder with the same file names. <strong>The original file is not modified.</strong>", "Writes a report <span class=\"code\">bao_cao_chuyen_ma.txt</span>: how many strings were converted, which styles changed font, and the places where the tool had to guess so you can check them by eye."])),
   ("How to run (command line)", "<p>The tool is in the <span class=\"code\">tcd</span> folder of the software. Run:</p><p><span class=\"code\">tcd_chuyenma.exe &lt;.dwg file or folder&gt; &lt;output folder&gt;</span></p><p>Open the drawing in the output folder as usual and read the report to see what to check.</p>"),
   ("Limits", li(["Text only; layer and block names are not changed.", "Thin-stroke (SHX) fonts become TrueType, so letter shapes differ from the original; text height is kept.", "Currently works on .dwg files."])),
   ("Note", "<p>A mouse-based guide will be added. " + CHECK["en"] + "</p>"),
  ])},
"boc-khoi-luong": {
 "vi": dict(
  title="Bóc khối lượng theo layer", desc="Hướng dẫn bóc khối lượng theo layer từ bản vẽ DWG/DXF và xuất bảng Excel bằng công cụ tcd_bockl.",
  lead="Đo và đếm theo từng layer rồi xuất Excel khối lượng và bảng báo giá. Tệp gốc không bị sửa.",
  secs=[
   ("Dùng khi nào", "<p>Bạn có bản vẽ đặt layer theo quy tắc và cần bảng khối lượng, báo giá nhanh để rà soát.</p>"),
   ("Công cụ làm gì", li(["Đọc bản vẽ .dwg hoặc .dxf, tính theo từng layer: chiều dài đường, diện tích vùng kín, diện tích hatch, và đếm block.", "Xuất Excel: trang Báo giá (công thức Excel, sửa ô thì tự tính lại), trang Diễn giải (mỗi hạng mục lấy từ layer/block nào), trang Chưa xếp hạng mục (layer chưa có trong bảng quy ước).", "Có thể gộp cả bộ hồ sơ thành một báo giá tổng hợp."])),
   ("Bảng quy ước và đơn giá", "<p>Công cụ làm việc theo một tệp Excel quy ước: mỗi dòng là một hạng mục (tên layer/block thuộc hạng mục, cách đo, hệ số, hao hụt, đơn giá). Bạn chỉnh tệp này cho phù hợp cách đặt layer và đơn giá của mình. <strong>Các giá trị mẫu đi kèm chỉ để tham khảo, hãy thay bằng đơn giá của bạn.</strong></p>"),
   ("Cách chạy (dòng lệnh)", "<p>Công cụ nằm trong thư mục <span class=\"code\">tcd</span> của phần mềm. Đặt tệp quy ước cùng thư mục và chạy:</p><p><span class=\"code\">tcd_bockl.exe &lt;bản vẽ .dwg/.dxf&gt; &lt;kết quả.xlsx&gt; --bang-gia &lt;bảng quy ước.xlsx&gt;</span></p>"),
   ("Giới hạn hiện tại", li(["Chưa trừ ô cửa khỏi tường; chiều cao tường dùng một số chung.", "Chưa tách theo vật liệu hay theo đường kính ống.", "Chỉ tính đối tượng trong không gian Model; chưa tách block để đo nét bên trong.", "Bản vẽ đặt tên layer, block không theo quy tắc sẽ không được nhận tự động; các layer này xuất hiện ở trang “Chưa xếp hạng mục” để bạn bổ sung vào bảng."])),
   ("Rất quan trọng", "<p><strong>" + CHECK["vi"] + "</strong> TCD CAD là công cụ hỗ trợ; người hành nghề chịu trách nhiệm về khối lượng, đơn giá và báo giá.</p>"),
  ]),
 "en": dict(
  title="Quantity take-off by layer", desc="How to take off quantities by layer from DWG/DXF drawings and export an Excel table with the tcd_bockl tool.",
  lead="Measure and count per layer, then export Excel quantities and a quotation. The original file is not modified.",
  secs=[
   ("When to use it", "<p>You have drawings with layers named by a convention and need quick quantity and quotation tables to review.</p>"),
   ("What the tool does", li(["Reads .dwg or .dxf and computes per layer: line length, closed-area, hatch area, and block counts.", "Exports Excel: a Quotation sheet (Excel formulas, edit a cell and it recalculates), an Explanation sheet (which layer/block each item came from), and an Unassigned sheet (layers not yet in your rules table).", "Can combine a whole drawing set into one summary quotation."])),
   ("Rules table and unit prices", "<p>The tool works from an Excel rules file: each row is an item (layer/block names belonging to it, how to measure, factor, waste, unit price). Edit it to match your layer naming and prices. <strong>The sample values shipped with it are for reference only; replace them with your own prices.</strong></p>"),
   ("How to run (command line)", "<p>The tool is in the <span class=\"code\">tcd</span> folder of the software. Place the rules file next to it and run:</p><p><span class=\"code\">tcd_bockl.exe &lt;drawing .dwg/.dxf&gt; &lt;result.xlsx&gt; --bang-gia &lt;rules table.xlsx&gt;</span></p>"),
   ("Current limits", li(["Door and window openings are not subtracted from walls; wall height uses one common value.", "No split by material or pipe diameter.", "Only objects in Model space are counted; blocks are not exploded to measure inner lines.", "Drawings whose layers and blocks do not follow a convention are not recognised automatically; those layers appear on the “Unassigned” sheet so you can add them to the table."])),
   ("Very important", "<p><strong>" + CHECK["en"] + "</strong> TCD CAD is a support tool; the practitioner is responsible for quantities, prices and quotations.</p>"),
  ])},
}

PUBLIC = ["in-hang-loat", "chuyen-ma-chu"]  # boc-khoi-luong: tính năng nâng cao, chưa công bố
LABEL = {"vi": ("Hướng dẫn", "Công cụ", "Quay lại Hướng dẫn"), "en": ("Guide", "Tools", "Back to the Guide")}

def tool_page(lang, slug):
    t = TOOLS[slug][lang]
    secs = "".join(f"<h2>{h}</h2>\n{b}\n" for h, b in t["secs"])
    back = f'<p><a href="{url(lang, "guide.html")}">← {LABEL[lang][2]}</a></p>'
    body = f"""<div class="page-head"><div class="wrap"><h1>{t['title']}</h1><p class="muted">{t['lead']}</p></div></div>
<div class="wrap"><div class="prose">
{secs}{back}</div></div>"""
    return shell(lang, f"tools/{slug}.html", f"{t['title']} – TCD CAD", t["desc"], body)

def tool_index(lang):
    h = {"vi": "Hướng dẫn từng công cụ", "en": "Guides for each tool"}[lang]
    items = "".join(f'<li><a href="{url(lang, f"tools/{s}.html")}">{TOOLS[s][lang]["title"]}</a><br><span class="muted small">{TOOLS[s][lang]["lead"]}</span></li>' for s in PUBLIC)
    return f"<h2>{h}</h2>\n<ul>{items}</ul>\n"

if __name__ == "__main__":
    for lg in ("vi", "en"):
        for s in PUBLIC:
            write(f"{prefix(lg)[1:] + '/' if lg=='en' else ''}tools/{s}.html", tool_page(lg, s))
