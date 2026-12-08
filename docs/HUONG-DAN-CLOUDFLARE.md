# Hướng dẫn bật nhận email (D1 + Turnstile) – dành cho giám đốc

Làm một lần, khoảng 15 phút, hoàn toàn trên trang quản trị Cloudflare. Không cần cài gì lên máy.
Tên menu có thể hơi khác khi Cloudflare đổi giao diện; mô tả "Bạn sẽ thấy" giúp bạn nhận ra đúng chỗ.

## Phần A. Tạo cơ sở dữ liệu D1

1. Vào https://dash.cloudflare.com và đăng nhập.
   *Bạn sẽ thấy:* danh sách tên miền/dịch vụ, menu dọc bên trái.
2. Menu trái chọn **Storage & Databases** (hoặc **Workers & Pages**) → **D1 SQL Database** → nút **Create database**.
   *Bạn sẽ thấy:* ô nhập tên.
3. Đặt tên `tcdcad-waitlist` → bấm **Create**.
   *Bạn sẽ thấy:* trang của cơ sở dữ liệu mới, có các thẻ như Tables, Console, Metrics.
4. Mở thẻ **Console**. Mở tệp `schema.sql` trong kho, chép TOÀN BỘ nội dung, dán vào ô lệnh, bấm **Execute**.
   *Bạn sẽ thấy:* thông báo chạy thành công. Thẻ **Tables** giờ có bảng `waitlist`.

## Phần B. Gắn D1 vào trang web (Pages)

1. **Workers & Pages** → bấm vào dự án `tcdcad.com` (dự án Pages đã nối với GitHub).
2. Thẻ **Settings** → mục **Bindings** (hoặc **Functions** → **D1 database bindings**) → **Add** → **D1 database**.
   *Bạn sẽ thấy:* hai ô: "Variable name" và "D1 database".
3. **Variable name** gõ đúng `DB` (viết hoa). **D1 database** chọn `tcdcad-waitlist`. Làm cho cả **Production** và **Preview**. Bấm **Save**.

## Phần C. Tạo Turnstile (chống spam)

1. Menu trái của Cloudflare chọn **Turnstile** → **Add widget**.
2. Đặt tên `tcdcad`. Ở **Hostname** thêm `tcdcad.com` và tên miền xem trước của dự án (dạng `ten-du-an.pages.dev`). Chế độ chọn **Managed**. Bấm **Create**.
   *Bạn sẽ thấy:* hai chuỗi ký tự: **Site Key** (công khai) và **Secret Key** (bí mật).
3. Chép **Site Key** → mở tệp `config.js` trong kho, dán vào `turnstileSiteKey: "…"`, lưu (commit).
4. Chép **Secret Key** → quay lại dự án Pages → **Settings** → **Variables and Secrets** → **Add** → loại **Secret**, tên `TURNSTILE_SECRET`, dán giá trị. Làm cho Production và Preview.
5. Thêm tiếp một Secret tên `IP_SALT`, giá trị là một chuỗi chữ-số ngẫu nhiên dài (ví dụ 30 ký tự). Dùng để băm địa chỉ IP.
   **Không bao giờ dán Secret Key vào config.js hay gửi qua chat.**

## Phần D. Triển khai lại và thử

1. Thẻ **Deployments** → bản mới nhất → **Retry deployment** (để nhận cấu hình mới).
2. Mở trang, nhập email ở gói Pro, tick đồng ý, bấm gửi.
   *Bạn sẽ thấy:* dòng xanh "Đã ghi nhận".
3. Vào D1 → **Console**, chạy `SELECT * FROM waitlist ORDER BY id DESC LIMIT 20;` để xem email vừa gửi.

## Phần E. Trang Đặt mua (khi mở bán)
1. Pages → dự án → **Settings** → **Variables and Secrets** → **Add** → loại **Secret**, tên `MAY_CHU_URL`, dán địa chỉ máy chủ giấy phép (Web app của Apps Script). Làm cho Production và Preview.
2. Thêm Secret `KHOA_WEB`: một chuỗi chữ-số ngẫu nhiên dài (ví dụ 40 ký tự). Dán **đúng chuỗi đó** vào Thuộc tính tập lệnh `KHOA_WEB` của máy chủ giấy phép (Apps Script → Cài đặt dự án → Thuộc tính tập lệnh). **Không gửi chuỗi này qua chat.**
3. Triển khai lại (Deployments → Retry deployment). Mở `/mua`: chưa điền gói và tài khoản ở bảng tính của máy chủ thì trang báo «chưa mở bán» là đúng.

## Việc thường làm

- Xem danh sách: `SELECT email, goi, ngon_ngu, thoi_gian FROM waitlist;`
- Xoá một người theo yêu cầu của họ: `DELETE FROM waitlist WHERE email = 'a@b.vn';`
- Nếu form báo "đang được thiết lập": chưa gắn `DB`, hoặc thiếu `TURNSTILE_SECRET`.
- Nếu form báo phải xác nhận không phải máy: kiểm tra Site Key đúng và Hostname trong Turnstile có tên miền đang mở.

## Xem góp ý của khách (bảng `phan_hoi`)

Biểu mẫu "Góp ý và liên hệ" trên website ghi vào bảng `phan_hoi` (tự tạo ở lần có người gửi đầu tiên).
- Xem 30 góp ý mới nhất: Cloudflare → D1 → `tcdcad-waitlist` → Console → chạy
  `SELECT id, thoi_gian, loai, noi_dung, email FROM phan_hoi ORDER BY id DESC LIMIT 30;`
- Loại: `gop_y` (góp ý), `bao_loi` (báo lỗi), `du_lieu` (yêu cầu về dữ liệu cá nhân: phải xử lý theo Chính sách quyền riêng tư).
- Đánh dấu đã xử lý: `UPDATE phan_hoi SET trang_thai = 'xong' WHERE id = 12;`
- Xoá theo yêu cầu của khách: `DELETE FROM phan_hoi WHERE email = 'a@b.vn';`

## Phần F. Tự nhận tiền chuyển khoản (khi bán tự động, B-06)

Khoảng 15 phút. **Không gửi các khoá qua chat**: tự tạo, dán thẳng vào từng chỗ.
1. **SePay** (sepay.vn): tạo tài khoản, nối tài khoản ngân hàng nhận tiền bán của công ty.
2. SePay → **Webhooks** → **Thêm webhook**: sự kiện «Có tiền vào»; địa chỉ `https://tcdcad.com/api/bao-co`; kiểu chứng thực **API Key**, dán một chuỗi chữ-số ngẫu nhiên dài (từ 32 ký tự, gọi là khoá SePay); định dạng dữ liệu **JSON**; bật «Tự động gửi lại khi server trả lỗi».
3. Cloudflare Pages → dự án → **Settings** → **Variables and Secrets** → thêm loại **Secret** (cho Production và Preview):
   - `KHOA_SEPAY`: đúng khoá SePay ở bước 2.
   - `KHOA_BAO_CO`: một chuỗi ngẫu nhiên khác, từ 32 ký tự.
   - `MAY_CHU_URL`: địa chỉ máy chủ giấy phép (đã có nếu làm Phần E).
   - `TAI_KHOAN_NHAN`: số tài khoản nhận tiền bán (bắt buộc: SePay nối nhiều tài khoản thì khoản vào tài khoản khác bị bỏ qua, không cấp mã).
   - Nên đặt xong bước 3 và 4 trước khi tạo webhook ở bước 2: webhook gửi tới lúc hàm thiếu biến thì nhận lỗi 503, khoản tiền về lúc đó không vào sổ (phải đối soát tay).
4. Máy chủ giấy phép (Apps Script → Cài đặt dự án → Thuộc tính tập lệnh): `KHOA_BAO_CO` = đúng chuỗi ở bước 3. Khi đã cấp quyền gửi thư cho máy chủ: thêm `TU_GUI_THU` = `co` (tự cấp mã, gửi thư cho khách) và `EMAIL_BAO` (email nhận báo khoản cần xem). Chưa có `TU_GUI_THU` thì máy chủ chỉ khớp đơn, người cấp mã bằng menu.
5. Triển khai lại trang (Deployments → Retry deployment). Thử: ghi một đơn nhỏ bằng menu của bảng tính, chuyển đúng số tiền với nội dung là mã đơn; trang `TienVe` của bảng tính có dòng mới.
