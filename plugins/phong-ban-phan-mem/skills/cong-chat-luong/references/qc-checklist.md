# QC checklist (kiểm tra tĩnh)

## 1. Build & CI
- [ ] `npm ci` (hoặc tương đương) chạy sạch từ đầu
- [ ] Lint 0 error, 0 warning mới
- [ ] Typecheck 0 lỗi
- [ ] Build production thành công, không warning mới quan trọng
- [ ] CI trên PR xanh toàn bộ job

## 2. Truy vết yêu cầu
- [ ] Mỗi AC (ID) có code hiện thực và ít nhất 1 test tự động
- [ ] Không có thay đổi ngoài phạm vi task (scope creep) chưa được PM duyệt
- [ ] Thông báo lỗi/nhãn đúng văn bản BA quy định

## 3. Chất lượng code
- [ ] Logic đúng, xử lý null/undefined/rỗng/biên
- [ ] Xử lý lỗi đầy đủ, không nuốt lỗi im lặng
- [ ] Không trùng lặp, không dead code, không `console.log`/debug sót
- [ ] Tên rõ nghĩa, hàm ngắn, một trách nhiệm
- [ ] Không `any`/ép kiểu nguy hiểm vô cớ; không TODO không có issue
- [ ] Tuân thủ kiến trúc & quy ước hiện có

## 4. Bảo mật
- [ ] Validate input ở biên; output encode chống XSS
- [ ] Query có tham số, không nối chuỗi SQL
- [ ] AuthN/AuthZ ở mọi endpoint; kiểm tra IDOR
- [ ] Không secret/khóa trong code, log, ảnh chụp; `.env` trong `.gitignore`
- [ ] Mật khẩu hash bằng thuật toán mạnh; cookie `HttpOnly`/`Secure`/`SameSite`
- [ ] CORS, CSRF, rate limit, header bảo mật (CSP, HSTS…)
- [ ] Dependency audit 0 high/critical; dependency mới có license phù hợp

## 5. Hiệu năng
- [ ] Không N+1 query; có index cho truy vấn mới
- [ ] Phân trang cho danh sách; không tải dữ liệu thừa
- [ ] FE: không re-render thừa, ảnh tối ưu, code splitting cho route nặng
- [ ] Bundle size không tăng bất thường (so với main)

## 6. Test & coverage
- [ ] Coverage dòng mới ≥ ngưỡng; tổng không giảm
- [ ] Test có assert có ý nghĩa (không test rỗng/snapshot vô nghĩa)
- [ ] Có test cho nhánh lỗi và biên, không chỉ happy path
- [ ] Test ổn định (không phụ thuộc thời gian thật, thứ tự, mạng ngoài)

## 7. UI/Design & a11y tĩnh
- [ ] Chỉ dùng design tokens, không hard-code màu/spacing
- [ ] Đủ trạng thái: loading/empty/error/success/disabled/focus
- [ ] HTML ngữ nghĩa, label/alt/aria đúng, thứ tự heading
- [ ] Tương phản đạt WCAG AA (chạy contrast check nếu tokens đổi)

## 8. Dữ liệu & migration
- [ ] Migration có down/rollback, an toàn với dữ liệu hiện có
- [ ] Không thao tác phá hủy dữ liệu không được duyệt
- [ ] Transaction / idempotency cho thao tác quan trọng

## 9. Tài liệu & cấu hình
- [ ] README/API docs/CHANGELOG cập nhật
- [ ] Biến môi trường mới có trong `.env.example` và tài liệu deploy

## 10. Git & PR hygiene
- [ ] Nhánh đúng quy ước, commit Conventional Commits
- [ ] PR mô tả rõ, liên kết task/AC, nhỏ và một mục đích
- [ ] Không file rác (build output, lock file lạ, file lớn)
