# Xem số lượt tải trên Google Sheet

Làm một lần, khoảng 10 phút. Không gửi mật khẩu cho ai, kể cả trợ lý AI.

## 1. Tạo mật khẩu
Tự nghĩ một chuỗi dài ít nhất 20 ký tự (chữ và số), hoặc để trình quản lý mật khẩu tạo.

## 2. Đặt mật khẩu trên Cloudflare
1. https://dash.cloudflare.com → **Workers & Pages** → dự án website.
2. **Settings** → **Variables and Secrets** → **Add**.
3. Type: **Secret**, tên `MA_BAO_CAO`, giá trị là mật khẩu ở bước 1 → **Save**.
4. Thẻ **Deployments** → bản mới nhất → **Retry deployment** để áp dụng.

## 3. Tạo bảng tính
1. Vào https://sheets.new, đặt tên "TCD CAD – Lượt tải".
2. **Tiện ích mở rộng** (Extensions) → **Apps Script**.
3. Xoá mã có sẵn, dán toàn bộ đoạn dưới đây, bấm **Lưu**.

```javascript
var NGUON = 'https://tcdcad.com/api/luot-tai';

function onOpen() {
  SpreadsheetApp.getUi().createMenu('TCD CAD').addItem('Cập nhật ngay', 'capNhat').addToUi();
}

function capNhat() {
  var ma = PropertiesService.getScriptProperties().getProperty('MA_BAO_CAO');
  if (!ma) throw new Error('Chưa đặt MA_BAO_CAO trong Project Settings > Script Properties');
  var res = UrlFetchApp.fetch(NGUON, { headers: { Authorization: 'Bearer ' + ma }, muteHttpExceptions: true });
  if (res.getResponseCode() !== 200) throw new Error('Máy chủ trả lỗi ' + res.getResponseCode() + ': ' + res.getContentText());
  var ngay = {};
  JSON.parse(res.getContentText()).dong.forEach(function (d) {
    var r = ngay[d.ngay] || (ngay[d.ngay] = { vi: 0, en: 0 });
    r[d.ngon_ngu === 'en' ? 'en' : 'vi'] += d.so;
  });
  var hang = Object.keys(ngay).sort().reverse().map(function (k) {
    return [k, ngay[k].vi, ngay[k].en, ngay[k].vi + ngay[k].en];
  });
  var tong = hang.reduce(function (s, h) { return [s[0] + h[1], s[1] + h[2], s[2] + h[3]]; }, [0, 0, 0]);
  var ss = SpreadsheetApp.getActiveSpreadsheet();
  var sh = ss.getSheetByName('Lượt tải') || ss.insertSheet('Lượt tải');
  sh.clearContents();
  var bang = [['Ngày', 'Trang tiếng Việt', 'Trang tiếng Anh', 'Cộng'], ['TỔNG', tong[0], tong[1], tong[2]]].concat(hang);
  sh.getRange(1, 1, bang.length, 4).setValues(bang);
  sh.getRange(1, 1, 2, 4).setFontWeight('bold');
  sh.getRange(1, 6).setValue('Cập nhật: ' + Utilities.formatDate(new Date(), 'Asia/Ho_Chi_Minh', 'dd/MM/yyyy HH:mm'));
  sh.setFrozenRows(2);
}

function batLich() {
  ScriptApp.getProjectTriggers().forEach(function (t) {
    if (t.getHandlerFunction() === 'capNhat') ScriptApp.deleteTrigger(t);
  });
  ScriptApp.newTrigger('capNhat').timeBased().everyDays(1).atHour(7).inTimezone('Asia/Ho_Chi_Minh').create();
}
```

## 4. Dán mật khẩu và chạy
1. Trong Apps Script: **Project Settings** (bánh răng) → **Script Properties** → **Add script property**: tên `MA_BAO_CAO`, giá trị là mật khẩu ở bước 1 → **Save**.
2. Quay lại **Editor**, chọn hàm `capNhat` → **Run**. Lần đầu Google hỏi cấp quyền cho chính mã của bạn: đọc kỹ rồi đồng ý.
3. Chọn hàm `batLich` → **Run**. Từ đó mỗi sáng (khoảng 7–8 giờ) bảng tự cập nhật.

## Lỗi thường gặp
- `503 not_configured`: chưa đặt `MA_BAO_CAO` trên Cloudflare, ngắn hơn 20 ký tự, hoặc chưa triển khai lại.
- `401 unauthorized`: mật khẩu hai nơi không giống nhau.
- Bảng chỉ có dòng TỔNG bằng 0: chưa có lượt tải nào.

## Đọc số cho đúng
Đây là số lần bấm nút tải trên website, không phải số người và không chắc tải xong.
