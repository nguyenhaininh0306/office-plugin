---
name: trang-thai-phong-ban
description: >
  This skill should be used when the user asks about the department's progress, e.g. "tình hình phòng ban",
  "PM báo cáo", "đang làm đến đâu", "còn bug nào", "status", "ai đang làm gì".
metadata:
  version: "0.1.0"
---

# Báo cáo trạng thái phòng ban

1. Đọc `.department/board.md`, các báo cáo mới nhất trong `qa/reports/`, và (nếu có GitHub) `gh pr list --state open`, `gh issue list --label bug --state open`, `gh run list --limit 5`, `gh release list --limit 3`.
2. Trả lời ngắn gọn bằng tiếng Việt:
   - Mục tiêu hiện tại và % hoàn thành (task DONE / tổng).
   - Bảng: thành viên → đang làm task gì → trạng thái.
   - PR đang mở + trạng thái CI/QC/Tester.
   - Bug mở theo mức độ (Blocker/Critical/Major/Minor).
   - Release gần nhất + bản deploy hiện tại.
   - Rủi ro / việc cần người dùng quyết định.
3. Nếu thông tin trên board lệch với GitHub, ưu tiên GitHub và cập nhật lại board.
4. Đề xuất một bước tiếp theo nếu có.
