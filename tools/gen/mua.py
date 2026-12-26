"""Trang Đặt mua (B-05): chọn gói, điền email, nhận số tiền, nội dung chuyển khoản và mã QR.
Gói và giá lấy từ máy chủ lúc mở trang (/api/dat-mua); chưa mở bán thì chỉ hiện «sắp mở bán», không hiện giá.
Trang để noindex, chưa vào menu và sitemap cho tới khi giám đốc mở bán (B-13)."""
from common import *
from legal import BAN_DONG_Y

M = {
"vi": dict(
    title="Đặt mua TCD CAD bản quyền",
    desc="Đặt mua mã bản quyền TCD CAD: chọn gói, chuyển khoản theo mã QR, nhận mã kích hoạt qua email.",
    h1="Đặt mua TCD CAD bản quyền",
    lead="Mã bản quyền dùng cho bản TCD CAD tải từ trang này: in và xuất PDF không giới hạn số trang, không có viền ghi chú của bản miễn phí, dùng được cho công việc của công ty, tổ chức.",
    loading="Đang tải các gói…",
    closed='Chưa mở bán trên website. Bạn có thể dùng <a href="/#download">bản miễn phí</a>, hoặc gửi tin ở mục <a href="/#contact">Liên hệ</a> để được báo khi mở bán.',
    err_load="Không tải được các gói. Vui lòng tải lại trang sau ít phút.",
    goi="Chọn gói", email="Email nhận mã kích hoạt", ten="Tên công ty hoặc người mua (không bắt buộc)",
    dt="Điện thoại (không bắt buộc)", ph="ten@congty.vn",
    cons='Tôi đã đọc và đồng ý <a href="/terms.html">Điều khoản sử dụng</a>, <a href="/privacy.html">Chính sách quyền riêng tư</a>, và đồng ý để công ty lưu email, tên, điện thoại để xử lý đơn hàng.',
    btn="Đặt mua",
    ck_h="Chuyển khoản để hoàn tất",
    ck_lead="Đơn của bạn đã được ghi. Vui lòng chuyển khoản <strong>đúng số tiền</strong> và <strong>ghi đúng nội dung</strong> dưới đây (hoặc quét mã QR bằng ứng dụng ngân hàng).",
    ck=[("don", "Mã đơn"), ("goi", "Gói"), ("tien", "Số tiền"), ("nh", "Ngân hàng"), ("stk", "Số tài khoản"), ("ctk", "Chủ tài khoản"), ("nd", "Nội dung chuyển khoản")],
    qr_alt="Mã QR chuyển khoản",
    sau="<p>Khi tiền về tài khoản công ty, chúng tôi gửi mã kích hoạt tới email của bạn (thường trong một ngày làm việc). Trong TCD CAD, chọn <strong>Help → Kích hoạt bản quyền…</strong> rồi dán mã.</p><p>Chuyển khoản sai số tiền hoặc thiếu nội dung thì đơn chưa tự cấp mã: vui lòng gửi tin ở mục <a href=\"/#contact\">Liên hệ</a> kèm mã đơn.</p>",
),
"en": dict(
    title="Buy a TCD CAD licence",
    desc="Buy a TCD CAD licence code: choose a plan, pay by bank transfer with a QR code, receive the activation code by email.",
    h1="Buy a TCD CAD licence",
    lead="The licence code works with the TCD CAD version downloaded from this site: unlimited printing and PDF export, no free edition border, and use in the work of a company or organisation.",
    loading="Loading plans…",
    closed='Online sales have not opened yet. You can use the <a href="/en/#download">free version</a>, or send a message in the <a href="/en/#contact">Contact</a> section to hear when sales open.',
    err_load="Could not load the plans. Please reload the page in a few minutes.",
    goi="Choose a plan", email="Email to receive the activation code", ten="Company or buyer name (optional)",
    dt="Phone (optional)", ph="name@company.com",
    cons='I have read and agree to the <a href="/en/terms.html">Terms of Use</a> and <a href="/en/privacy.html">Privacy Policy</a>, and agree that the company stores my email, name and phone to process the order.',
    btn="Place order",
    ck_h="Pay by bank transfer",
    ck_lead="Your order is recorded. Please transfer <strong>the exact amount</strong> with <strong>the exact transfer description</strong> below (or scan the QR code with your banking app).",
    ck=[("don", "Order"), ("goi", "Plan"), ("tien", "Amount"), ("nh", "Bank"), ("stk", "Account number"), ("ctk", "Account name"), ("nd", "Transfer description")],
    qr_alt="Bank transfer QR code",
    sau="<p>When the payment reaches the company account, we email your activation code (usually within one working day). In TCD CAD, choose <strong>Help → Activate License…</strong> and paste the code.</p><p>If the amount or the description is wrong, the order cannot be matched automatically: please send a message in the <a href=\"/en/#contact\">Contact</a> section with your order number.</p>",
),
}


def mua_page(lang):
    a = M[lang]
    dl = "".join(f'<dt>{t}</dt><dd data-ck="{k}"></dd>' for k, t in a["ck"])
    body = f"""<div class="page-head"><div class="wrap"><h1>{a['h1']}</h1><p class="muted">{a['lead']}</p></div></div>
<div class="wrap"><div class="prose">
<p class="mua-tt" data-mua-tt>{a['loading']}</p>
<p class="mua-tt" data-mua-dong hidden>{a['closed']}</p>
<p class="mua-tt" data-mua-loi hidden>{a['err_load']}</p>
<form class="waitlist mua" data-mua hidden novalidate>
  <fieldset class="goi-list"><legend class="lbl">{a['goi']}</legend><div data-goi-list></div></fieldset>
  <label class="lbl" for="mua-email">{a['email']}</label>
  <input type="email" id="mua-email" name="email" autocomplete="email" inputmode="email" required maxlength="254" placeholder="{a['ph']}">
  <label class="lbl" for="mua-ten">{a['ten']}</label>
  <input type="text" id="mua-ten" name="ten" autocomplete="organization" maxlength="100">
  <label class="lbl" for="mua-dt">{a['dt']}</label>
  <input type="tel" id="mua-dt" name="dien_thoai" autocomplete="tel" inputmode="tel" maxlength="30">
  <div class="hp" aria-hidden="true"><label>Website <input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
  <label class="check"><input type="checkbox" name="consent" required data-ban="{BAN_DONG_Y}"><span>{a['cons']}</span></label>
  <div class="ts" data-turnstile></div>
  <button class="btn btn-block" type="submit">{a['btn']}</button>
  <p class="form-msg" role="status" aria-live="polite"></p>
</form>
<section class="ck" data-ck-box hidden aria-labelledby="ck-h">
  <h2 id="ck-h">{a['ck_h']}</h2>
  <p>{a['ck_lead']}</p>
  <dl>{dl}</dl>
  <img data-ck-qr alt="{esc(a['qr_alt'])}" width="280" height="320" hidden>
  {a['sau']}
</section>
</div></div>"""
    return shell(lang, "mua.html", a["title"], a["desc"], body, robots="noindex, nofollow",
                 extra_head='<script src="/assets/js/mua.js?v=2" defer></script>\n')
