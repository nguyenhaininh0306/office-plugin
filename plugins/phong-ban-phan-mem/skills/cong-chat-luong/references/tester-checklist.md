# Tester checklist (kiểm thử động)

## 1. Test case từ AC
- [ ] Mỗi AC có ≥ 1 TC dương + ≥ 1 TC âm
- [ ] Áp dụng phân vùng tương đương, giá trị biên, bảng quyết định, chuyển trạng thái
- [ ] Ma trận truy vết AC ↔ TC ↔ kết quả

## 2. Chức năng
- [ ] Toàn bộ TC ưu tiên cao/trung bình đã chạy
- [ ] Mọi thông báo lỗi/thành công đúng nội dung
- [ ] Phân quyền: từng vai trò, khách chưa đăng nhập, phiên hết hạn

## 3. E2E đa trình duyệt (Playwright)
- [ ] Chromium, Firefox, WebKit
- [ ] Luồng chính + luồng lỗi quan trọng tự động hóa trong `tests/e2e/`
- [ ] Lưu trace/screenshot/video cho test fail

## 4. Responsive & thiết bị
- [ ] 360, 390, 768, 1024, 1280, 1920 px; xoay ngang
- [ ] Mobile Chrome (Pixel), Mobile Safari (iPhone)
- [ ] Không tràn ngang, không chữ bị cắt, vùng chạm ≥ 44px

## 5. Accessibility
- [ ] axe-core: 0 serious/critical
- [ ] Toàn bộ luồng dùng được chỉ bằng bàn phím, focus nhìn thấy
- [ ] Screen reader đọc đúng nhãn (kiểm tra cây accessibility)
- [ ] Zoom 200% không vỡ layout; `prefers-reduced-motion` được tôn trọng

## 6. Hiệu năng
- [ ] Lighthouse mobile ≥ ngưỡng các hạng mục
- [ ] Core Web Vitals đạt ngưỡng
- [ ] API p95 đạt ngưỡng (k6/autocannon nếu có)

## 7. Bảo mật động
- [ ] Payload XSS (`<script>`, `"><img onerror>`) ở mọi input & URL param
- [ ] Payload SQLi/NoSQLi cơ bản
- [ ] IDOR: đổi id tài nguyên của người khác
- [ ] Truy cập API khi chưa đăng nhập / token sai / hết hạn
- [ ] Upload file: loại sai, quá lớn, tên độc hại (nếu có)

## 8. Độ bền & lỗi mạng
- [ ] Offline, mạng chậm (Slow 3G), timeout API → thông báo hợp lý, không treo
- [ ] Double click submit không tạo bản ghi trùng
- [ ] Refresh/back/forward giữa luồng
- [ ] Console không có error; network không có 4xx/5xx bất thường

## 9. Hồi quy
- [ ] Toàn bộ test suite hiện có pass
- [ ] Smoke test các tính năng lân cận bị ảnh hưởng
- [ ] Bug cũ đã sửa không tái xuất hiện

## 10. Dữ liệu & i18n
- [ ] Tiếng Việt có dấu, emoji, chuỗi rất dài, khoảng trắng đầu/cuối
- [ ] Định dạng ngày/giờ/múi giờ (Asia/Ho_Chi_Minh), tiền tệ VND, số
- [ ] Dữ liệu rỗng, 1 phần tử, rất nhiều phần tử (phân trang)
