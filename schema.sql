-- Bảng nhận email "Báo tôi khi mở bán / có bản tải" (Cloudflare D1)
-- Chạy trong: Cloudflare > Workers & Pages > D1 > (cơ sở dữ liệu) > Console
CREATE TABLE IF NOT EXISTS waitlist (
  id        INTEGER PRIMARY KEY AUTOINCREMENT,
  email     TEXT    NOT NULL,                                     -- email đã chuẩn hoá chữ thường
  goi       TEXT    NOT NULL CHECK (goi IN ('free','pro','max')), -- gói quan tâm
  ngon_ngu  TEXT    NOT NULL CHECK (ngon_ngu IN ('vi','en')),
  dong_y    INTEGER NOT NULL DEFAULT 1,                           -- 1 = đã tick đồng ý
  thoi_gian TEXT    NOT NULL,                                     -- giờ UTC, dạng ISO 8601
  ip_bam    TEXT,                                                 -- IP đã băm (SHA-256), chỉ để chống spam
  UNIQUE (email, goi)
);
CREATE INDEX IF NOT EXISTS idx_waitlist_ip_time ON waitlist (ip_bam, thoi_gian);

-- Bảng góp ý / báo lỗi (tự tạo bởi functions/api/feedback.js ở lần gọi đầu; ghi ở đây để tham khảo)
CREATE TABLE IF NOT EXISTS phan_hoi (
  id         INTEGER PRIMARY KEY AUTOINCREMENT,
  loai       TEXT NOT NULL,            -- gop_y | bao_loi | du_lieu
  noi_dung   TEXT NOT NULL,
  email      TEXT,                     -- có thể trống
  ngon_ngu   TEXT NOT NULL,
  dong_y     INTEGER NOT NULL DEFAULT 1,
  thoi_gian  TEXT NOT NULL,
  ip_bam     TEXT,
  trang_thai TEXT NOT NULL DEFAULT 'moi'
);
CREATE INDEX IF NOT EXISTS idx_phan_hoi_ip_time ON phan_hoi (ip_bam, thoi_gian);

-- Lượt xem trang (tự tạo bởi functions/api/xem.js; ghi ở đây để tham khảo). Chỉ là số cộng, không có dòng nào của riêng một người.
CREATE TABLE IF NOT EXISTS luot_xem (
  ngay TEXT NOT NULL, trang TEXT NOT NULL, ngon_ngu TEXT NOT NULL, nguon TEXT NOT NULL,
  quoc_gia TEXT NOT NULL, may TEXT NOT NULL,          -- may: dien_thoai | may_tinh
  xem INTEGER NOT NULL DEFAULT 0, vao INTEGER NOT NULL DEFAULT 0,  -- vao: lượt truy cập (trang đầu của phiên)
  PRIMARY KEY (ngay, trang, ngon_ngu, nguon, quoc_gia, may)
);
