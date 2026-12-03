/*
 * CẤU HÌNH TCD CAD – giám đốc chỉ cần sửa tệp này (không cần biết lập trình).
 * Giữ nguyên dấu nháy "..." và dấu phẩy ở cuối mỗi dòng. Để trống "" thì dòng đó tự ẩn trên website; điền vào là tự hiện.
 * Đây là tệp CÔNG KHAI: KHÔNG dán mật khẩu / khoá bí mật vào đây.
 */
window.TCD_CONFIG = {
  // Đường dẫn tải bộ cài. Để trống "" thì nút hiện "Sắp có".
  // Khi có tệp, điền:  https://dl.tcdcad.com/TCD_CAD_Setup_Latest.exe
  downloadUrl: "https://dl.tcdcad.com/TCD_CAD_Setup_Latest.exe",

  // Video giới thiệu trên YouTube: dán MÃ VIDEO (11 ký tự sau v= trong link), để trống "" thì ẩn khung video.
  // Ví dụ link https://www.youtube.com/watch?v=AbCdEfGhIjK  ->  vi: "AbCdEfGhIjK"
  demoVideo: { vi: "scuRnOrPIhQ", en: "WkGRFgrTk6g" },

  // Số lượt in/xuất PDF tối đa của gói Free (hiển thị trên trang chủ).
  freePrintLimit: 1000,

  // Khoá CÔNG KHAI (Site Key) của Cloudflare Turnstile. Khoá bí mật (Secret Key) KHÔNG để ở đây.
  turnstileSiteKey: "0x4AAAAAAGaveuTPa8WFxgld",

  // Liên hệ hiển thị trên trang
  contact: {
    email: "",   // ví dụ: hotro@tcdcad.com  (để trống = không hiện)
    zalo: ""     // số điện thoại Zalo (chỉ chữ số) hoặc link https://zalo.me/... (để trống = không hiện)
  },

  // Thông tin doanh nghiệp (chân trang và trang pháp lý)
  company: {
    name: "",     // tên công ty đầy đủ; để trống = hiện "Công ty Tân Cổ Điển (NEW ROMA)"
    taxId: "",    // mã số thuế
    address: "",  // địa chỉ trụ sở
    phone: "",    // điện thoại
    email: ""     // email công ty / liên hệ về quyền riêng tư
  },

  // Logo "Đã thông báo Bộ Công Thương": để trống đến khi đăng ký xong.
  // Khi có: đặt tệp ảnh vào assets/img/ rồi điền, ví dụ logo: "/assets/img/bocongthuong.png"
  moit: {
    logo: "",
    url: ""
  },

  // Nơi công bố mã nguồn đã sửa của thư viện acadrust (MPL-2.0)
  openSourceLink: "https://dl.tcdcad.com/acadrust-tcd-1.0.0.zip"
};
