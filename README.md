# tcdcad.com – website TCD CAD

Trang tĩnh (HTML + CSS + JavaScript thuần), chạy trên Cloudflare Pages. **Không có bước build, không Node, không package.json.**
Chỉ phần nhận email dùng Cloudflare Pages Functions + D1.

## Cấu trúc thư mục

| Đường dẫn | Nội dung |
|---|---|
| `index.html`, `en/index.html` | Trang chủ tiếng Việt / tiếng Anh |
| `terms.html`, `privacy.html`, `open-source.html`, `changelog.html`, `guide.html` | Trang phụ tiếng Việt (bản tiếng Anh trong `en/`) |
| `404.html` | Trang báo lỗi |
| `config.js` | **Thông tin giám đốc tự điền** (xem dưới) |
| `version.json`, `changelog.json` | Thông tin bản cài và nhật ký cập nhật |
| `assets/css`, `assets/js`, `assets/img`, `assets/fonts` | Giao diện, mã, hình, phông Be Vietnam Pro (OFL) |
| `functions/api/subscribe.js` | Hàm nhận email (chạy trên Cloudflare) |
| `functions/api/xem.js` | Đếm lượt xem trang, lượt truy cập (D1, bảng `luot_xem`; chỉ số cộng, không cookie, không IP). Máy của mình mở một lần `https://tcdcad.com/?khong-dem=1` để không bị đếm. Đọc số qua `/api/luot-tai`, thử bằng `tools/thu/thu_xem.py` |
| `mua.html`, `en/mua.html`, `functions/api/dat-mua.js`, `assets/js/mua.js` | Trang Đặt mua và hàm nhận đơn (xem mục «Trang Đặt mua») |
| `tools/thu/` | Bài thử hàm Cloudflare chạy bằng Edge trên máy (không cần Node) |
| `schema.sql` | Lệnh tạo bảng D1 |
| `docs/HUONG-DAN-CLOUDFLARE.md` | Hướng dẫn bật D1 + Turnstile từng bước |
| `_headers` | Bảo mật (CSP…) và bộ nhớ đệm |
| `sitemap.xml`, `robots.txt`, `favicon.*` | SEO, biểu tượng |
| `llms.txt` | Tóm tắt tiếng Anh cho trợ lý AI (ChatGPT, Claude…) đọc: chỉ ghi điều đã có trên trang. Đổi định dạng hỗ trợ hay giới hạn bản miễn phí thì sửa cả ở đây |

Cài đặt Cloudflare Pages: không có lệnh build; thư mục xuất bản là thư mục gốc (`/`).
Lưu ý: vì phục vụ thư mục gốc, các tệp như `README.md`, `schema.sql` cũng truy cập được công khai; chúng không chứa bí mật.

## Sửa thông tin: `config.js`

Mở `config.js` trên GitHub, bấm biểu tượng bút chì, sửa giá trị giữa hai dấu nháy, rồi lưu (commit). Giữ nguyên dấu nháy và dấu phẩy.
- `downloadUrl`: link bộ cài. Để trống thì nút hiện "Sắp có". Khi có: `https://dl.tcdcad.com/TCD_CAD_Setup_Latest.exe`
- `freePrintLimit`: giới hạn in/xuất PDF của bản miễn phí (mặc định 1000). Con số chỉ hiện trong Điều khoản sử dụng, không hiện ở trang chủ.
- `turnstileSiteKey`: khoá công khai Turnstile.
- `contact`: email, Zalo hỗ trợ. `company`: tên, mã số thuế, địa chỉ, điện thoại, email. **Để trống thì dòng đó tự ẩn trên website** (hiện đang để trống; khách gửi góp ý qua biểu mẫu).
- `moit`: logo "Đã thông báo Bộ Công Thương" (để trống đến khi đăng ký xong).
- `openSourceLink`: nơi công bố mã nguồn đã sửa của acadrust.

## Khi có bản cài mới

Kịch bản phát hành của công ty làm các bước này; ghi ở đây để biết dạng tệp.

1. Tải lên `dl.tcdcad.com`: bộ cài `TCD_CAD_Setup_<bản>.exe` và tệp khách tải `TCD_CAD_Setup_<bản>.zip` (bộ cài và lối tắt «Hướng dẫn cài đặt» mở `install.html`).
2. Tính SHA-256 của tệp khách tải (Windows PowerShell): `Get-FileHash TCD_CAD_Setup_<bản>.zip -Algorithm SHA256`.
3. Sửa `version.json`:
   ```json
   { "version": "1.0.4", "date": "2026-12-15", "size_bytes": 48000000, "sha256": "chữ-thường-64-ký-tự", "file": "TCD_CAD_Setup_1.0.4.zip" }
   ```
   `size_bytes`, `sha256` là của tệp trong `file`. Nút tải (`/tai`) chuyển tới `https://dl.tcdcad.com/<file>` khi `file` đúng dạng `TCD_CAD_Setup_<version>.zip` (hoặc `.exe`); thiếu `file` thì tới `TCD_CAD_Setup_<version>.exe`.
4. Thêm một mục ở ĐẦU `changelog.json` (mới nhất trên cùng):
   ```json
   [ { "version": "1.0.0", "date": "2026-12-15", "vi": ["Bản phát hành đầu tiên"], "en": ["First release"] } ]
   ```
5. Điền `downloadUrl` trong `config.js`.

## Nhận email (D1, Turnstile)

Xem `docs/HUONG-DAN-CLOUDFLARE.md`. Khi chưa bật, biểu mẫu báo "đang được thiết lập", không mất dữ liệu.

## Trang Đặt mua (`/mua`)

Khách chọn gói, điền email, nhận số tiền, tài khoản, nội dung chuyển khoản (mã đơn) và mã QR (ảnh từ `img.vietqr.io`, đã mở trong CSP `img-src`). Gói, giá và tài khoản ngân hàng **không nằm trong kho này**: hàm `functions/api/dat-mua.js` hỏi máy chủ giấy phép của công ty lúc mở trang; máy chủ chưa có gói đang bán hoặc chưa có tài khoản thì trang chỉ báo «chưa mở bán», không hiện giá.
- Trang để `noindex`, chưa có trong menu và `sitemap.xml`: mở bán thì thêm liên kết và sitemap.
- Biến Cloudflare Pages (Settings → Variables and Secrets, loại **Secret**): `MAY_CHU_URL` (địa chỉ máy chủ giấy phép), `KHOA_WEB` (bắt buộc; chuỗi ngẫu nhiên dài, trùng thuộc tính `KHOA_WEB` của máy chủ); dùng chung `DB`, `TURNSTILE_SECRET`, `IP_SALT` với phần nhận email. Thiếu `MAY_CHU_URL` thì trang báo chưa mở bán.
- Chống phá: Turnstile, tối đa 5 lượt đặt mỗi 10 phút một IP (bảng D1 `dat_mua_luot` chỉ giữ IP đã băm và giờ, tự tạo), ô bẫy, chỉ nhận từ chính trang này.
- Bằng chứng đồng ý (B-29): ô đồng ý mang `data-ban` = phiên bản Điều khoản và Quyền riêng tư (`BAN_DONG_Y` trong `tools/gen/legal.py`, lấy từ ngày cập nhật hai trang); trang gửi kèm đơn, hàm kiểm dạng rồi chuyển máy chủ; máy chủ ghi giờ, phiên bản, ngôn ngữ trang vào cột DongY của đơn.
- Bài thử: `python -X utf8 tools/thu/thu_dat_mua.py` (Edge không giao diện; giả fetch, D1, bộ nhớ đệm).

## Trang xem trước kín

`functions/[[path]].js` mở một bản xem trước của website cho người có đúng đường link; kho này chỉ giữ dấu băm của mã trong link, nội dung nằm ở kho tệp của công ty. `_routes.json` chỉ đưa địa chỉ `/beta…` (cùng `/api/*`, `/tai`) qua hàm; mã sai thì ra trang 404 như thường. Mọi trang xem trước trả `X-Robots-Tag: noindex` và không cho lưu tạm.

- Phần `/api/` của bản xem trước (góp ý, tài khoản, đơn thử) dùng bảng D1 mang tiền tố `xt_`, không đụng bảng đang dùng. Mã phát ra là mã mẫu.
- **Không ghi đường link kín** vào kho này, vào PR hay chỗ công khai nào.
- Đóng bản xem trước: xoá `functions/[[path]].js`, bỏ `/beta*` trong `_routes.json`; xoá thư mục của bản xem trước trong kho tệp; xoá sáu bảng `xt_…` trong D1 (có thông tin người thử).

## Xem thử trên máy

Chạy `python3 -m http.server 8000` trong thư mục gốc rồi mở http://localhost:8000 (phần nhận email chỉ chạy trên Cloudflare).

## Các mục `[CẦN ĐIỀN]` / chờ

- `config.js` (đang tạm ẩn): tên công ty đầy đủ, mã số thuế, địa chỉ, điện thoại, email, Zalo, `downloadUrl`, `turnstileSiteKey`, logo Bộ Công Thương, `openSourceLink`.
- `version.json`, `changelog.json`: khi có bản cài đầu tiên.
- Video demo và ảnh chụp phần mềm (đang là khung trống ở mục "Xem phần mềm làm việc").
- Trang pháp lý (`terms`, `privacy`, `open-source`): là **BẢN NHÁP**, đang để `noindex` và chưa vào `sitemap.xml`. Sau khi luật sư duyệt: bỏ dòng cảnh báo, bỏ thẻ `noindex`, thêm vào sitemap. Chỗ cần luật sư/giám đốc điền: số ngày báo trước khi đổi gói Free, chi tiết hoàn tiền, tên nhà cung cấp AI, đánh giá chuyển dữ liệu ra nước ngoài.

## Quy tắc lời văn (pháp lý)

Không nhắc công nghệ bên trong; không so sánh/ám chỉ thay thế sản phẩm của hãng khác; không dùng nhận diện của Autodesk; về cảnh báo của Windows chỉ dùng đúng đoạn ở mục 3 trang Hướng dẫn (so mã SHA-256 trước, khác mã thì không chạy), không bảo khách tắt bảo vệ của Windows; không quảng cáo những điều chưa kiểm chứng hay số liệu chưa có thật. Giữ đúng khi sửa nội dung.

## Chưa hiện (cố ý)

Mục Gói trả phí (Pro/Max) và biểu mẫu chờ mở bán đã gỡ khỏi trang chủ. Máy chủ vẫn chấp nhận `goi` = free/pro/max nên sau này bật lại không cần đổi cơ sở dữ liệu.

## Sửa nội dung trang: dùng bộ sinh trang

Các trang `.html` (VI + EN) được **sinh ra từ mã Python trong `tools/gen/`** để hai ngôn ngữ luôn khớp nhau.
- Sửa chữ: `tools/gen/home.py` (trang chủ, hướng dẫn), `tools/gen/tools.py` (hướng dẫn công cụ), `tools/gen/legal.py` (điều khoản, quyền riêng tư, mã nguồn mở, nhật ký, 404).
- Chạy `python3 tools/gen/make.py` để sinh lại, rồi `python3 tools/gen/kiem_tra.py` để kiểm tra (cần `pip install beautifulsoup4 lxml html5lib`).
- **Đừng sửa tay các tệp .html**: lần sinh sau sẽ ghi đè. Tệp không sinh (sửa trực tiếp): `config.js`, `version.json`, `changelog.json`, `assets/`, `_headers`, `sitemap.xml`, `functions/`.
- Chỉ máy phát triển cần Python; Cloudflare chỉ phục vụ tệp đã sinh (không có bước build).

## Nhận báo có (`/api/bao-co`, B-06)

Dịch vụ báo có SePay gửi mỗi khoản tiền vào tài khoản công ty tới `functions/api/bao-co.js`; hàm kiểm khoá ở đầu `Authorization: Apikey …`, bỏ qua tiền ra và tài khoản khác, rồi chuyển cho máy chủ giấy phép. Máy chủ khớp mã đơn trong nội dung chuyển khoản, cấp mã và gửi thư cho khách khi đúng đơn, đúng tiền; lệch thì giữ lại cho người xem. Không trang nào gọi hàm này, và hàm không ghi nội dung chuyển khoản.
- Biến Cloudflare Pages (loại **Secret**): `KHOA_SEPAY` (khoá API đặt ở webhook SePay), `KHOA_BAO_CO` (chuỗi ngẫu nhiên từ 32 ký tự, trùng thuộc tính `KHOA_BAO_CO` của máy chủ), `MAY_CHU_URL`, `TAI_KHOAN_NHAN` (số tài khoản nhận tiền bán; tiền vào tài khoản khác bị bỏ qua). Thiếu biến nào thì hàm trả 503, không chuyển gì.
- Trả lời theo SePay: 200 kèm `{"success": true}` là đã nhận; máy chủ lỗi thì 500 để SePay gửi lại (máy chủ chống trùng theo mã giao dịch).
- Bài thử: `python -X utf8 tools/thu/thu_bao_co.py` (Edge không giao diện, giả fetch; không cần Node, Cloudflare). Các bước bật: `docs/HUONG-DAN-CLOUDFLARE.md` Phần F.
