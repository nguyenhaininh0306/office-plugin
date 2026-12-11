---
name: pm
description: >
  This skill should be used when the user gives an order to the PM or the software department,
  e.g. "/pm ...", "PM ơi làm ...", "giao cho phòng ban ...", "làm tính năng ...", "sửa lỗi ...",
  "build app ...", "release bản mới", or wants the team of agents (PM, BA, Designer, Frontend,
  Backend, QC, Tester) to plan, build, test and ship software end-to-end.
metadata:
  version: "0.1.0"
---

# Điều phối phòng ban qua PM

Nếu phiên hiện tại chính là agent `pm` (khởi động bằng `claude --agent phong-ban-phan-mem:pm`), bỏ qua việc gọi agent `pm` ở Bước 1 và 4: tự lập kế hoạch, tự review, và trực tiếp gọi các agent còn lại theo các bước dưới đây.

Đây là quy trình chính. Người dùng ra lệnh cho PM; PM (agent `pm`, model Opus) lên kế hoạch và review; phiên hiện tại đóng vai **điều phối viên** phát việc cho các agent khác (QC, Tester dùng Opus; BA, Designer, FE, BE dùng Sonnet) theo đúng kế hoạch của PM. Lý do: một subagent không thể tự gọi subagent khác, nên điều phối viên là "cánh tay" của PM.

## Bước 0: Chuẩn bị
1. Kiểm tra dự án đã có `.department/config.md` chưa. Nếu chưa, chạy skill `khoi-tao-phong-ban` trước (hỏi ngắn gọn stack, repo, nơi deploy).
2. Nếu chưa có repo GitHub hoặc chưa đăng nhập (`gh auth status` lỗi), báo người dùng cách kết nối (xem skill `github-phat-hanh`), vẫn tiếp tục phần việc không cần GitHub.

## Bước 1: PM lập kế hoạch
Gọi agent `pm` với nguyên văn lệnh của người dùng + đường dẫn tới `.department/`. Nhận về khối JSON kế hoạch.
- Nếu `questions_for_owner` không rỗng: hỏi người dùng (AskUserQuestion, tối đa 4 câu), gửi câu trả lời lại cho `pm` để chốt kế hoạch.
- Hiển thị cho người dùng bảng kế hoạch ngắn: task, người làm, phụ thuộc.
- Tạo task list (TaskCreate) cho từng task để người dùng theo dõi tiến độ.

## Bước 2: Phát việc theo phase
Với mỗi phase theo thứ tự:
- Gọi agent tương ứng (`ba`, `designer`, `frontend-dev`, `backend-dev`, `qc`, `tester`) với prompt **tự chứa**: id task, `instructions`, `inputs`, `deliverables`, `acceptance_criteria`, và nhắc đọc `.department/config.md`.
- Task trong phase có `"parallel": true` → gọi các agent đồng thời trong cùng một lượt.
- Ghi kết quả từng agent vào `.department/board.md` (trạng thái, link PR, file, verdict).
- **Designer trả `TRẠNG THÁI: CHỜ GEMINI`** (skill `gemini-neon`, chế độ relay qua gói Gemini Pro): ghi task là `Chờ Gemini` trên board, hiển thị nguyên khối hướng dẫn đó cho người dùng và dừng phase design (các task không phụ thuộc design vẫn chạy tiếp). Khi người dùng nhắn "Gemini xong <task-id>" → gọi lại `designer` với cùng task + "response.md đã có, làm Bước 3 của skill gemini-neon". Không tự gọi `agy`/`gemini` thay người dùng.

## Bước 3: Vòng chất lượng (không được bỏ)
1. Sau khi dev mở PR → gọi `qc`. Nếu `CHANGES_REQUESTED` → giao lỗi về đúng dev → lặp lại QC.
2. QC `APPROVED` → gọi `tester`. Nếu `FAIL` → giao bug cho dev → sau khi sửa gọi lại **cả** `qc` và `tester` (hồi quy).
3. Giới hạn 3 vòng sửa cho cùng một lỗi; quá giới hạn thì dừng, gọi `pm` đánh giá lại và báo người dùng.

## Bước 4: PM review & quyết định release
Gọi `pm` với toàn bộ báo cáo (`qa/reports/*`, board). PM trả GO / NO-GO.
- GO → chạy skill `github-phat-hanh` (merge, tag, release, deploy) theo chính sách trong `.department/config.md`.
- NO-GO → quay lại Bước 2 với task sửa lỗi PM sinh ra.

## Bước 5: Báo cáo người dùng
Ngắn gọn: đã giao gì, kết quả, link PR/release/deploy, bug còn mở (nếu có), việc cần người dùng quyết định.

## Quy tắc chung
- Không tự làm thay agent chuyên môn; nếu agent trả kết quả thiếu, giao lại kèm nhận xét cụ thể.
- Không bao giờ bỏ qua QC và Tester cho thay đổi code.
- Mọi thao tác không thể hoàn tác (xóa nhánh/dữ liệu, deploy production khi config yêu cầu duyệt) phải hỏi người dùng trước.
