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
