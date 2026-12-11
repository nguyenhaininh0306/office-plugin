---
name: gemini-neon
description: >
  This skill should be used by the designer agent (and by the coordinator / PM session) whenever a
  design task is handed to the designer, or when the user says "nhờ Gemini design", "dùng Gemini Neon",
  "cowork với Gemini", "gửi brief cho Gemini", "Gemini làm xong rồi". It defines how the designer
  co-works with Google Gemini 4 Neon: write a self-contained brief, get Gemini's design output
  (automatically via API key, or through the owner's Gemini Pro account in relay mode), then review
  and integrate it.
metadata:
  version: "0.1.0"
---

# Cowork với Gemini 4 Neon

Designer (Claude) là **người chịu trách nhiệm** bản thiết kế; Gemini 4 Neon là **người vẽ thứ hai**. Claude viết brief, Gemini sinh phương án, Claude review, chỉnh và hợp nhất vào `design/`.

## Chọn chế độ (kiểm tra theo thứ tự)

1. **Tự động (API key)**: chỉ khi lệnh `gemini-api whoami` chạy thành công (đã cài [gemini-api CLI](https://github.com/google-gemini/gemini-api-cli) và đã có API key AI Studio có bật billing). Tính tiền theo token, tách khỏi gói Gemini Pro.
2. **Relay qua gói Gemini Pro (mặc định)**: mọi trường hợp còn lại. Chủ dự án tự chạy Gemini bằng tài khoản Pro của mình; Claude **không** tự gọi `agy`, `gemini` hay mở trang Gemini, vì Google không cho công cụ bên thứ ba tự động dùng gói Pro cá nhân (có thể bị khóa tài khoản).

Không bao giờ hỏi, đọc, in hay ghi API key ra file trong repo.

## Bước 1: Viết brief (cả hai chế độ)
Tạo `design/gemini/<task-id>/brief.md`, **tự chứa** (Gemini không đọc được hội thoại này):
- Bối cảnh sản phẩm, người dùng, 3 tính từ cảm xúc, hướng thẩm mỹ đã chọn (theo skill `design-he-thong`).
- Yêu cầu màn hình: tóm tắt từ `docs/requirements/`, danh sách màn, trạng thái cần có (default/hover/focus/disabled/loading/empty/error/success).
- Ràng buộc: dán nội dung `design/tokens.json` nếu đã có (bắt buộc tuân thủ), luật chống "một màu", tương phản WCAG AA, breakpoint 360/768/1280/1920, light + dark.
- Đầu ra yêu cầu Gemini trả, **đúng định dạng**:
  - Mỗi màn một file HTML tĩnh tự chứa (Tailwind CDN được phép), bọc trong khối ```html có dòng đầu là `<!-- file: <ten-man>.html -->`.
  - Một khối ```json `tokens` nếu đề xuất token mới.
  - Một đoạn ngắn giải thích concept và lý do chọn màu.

## Bước 2a: Chế độ tự động
```bash
gemini-api generate -m gemini-4-neon --stream=false \
  --system "You are a senior product designer. Follow the brief exactly. Output only the requested blocks." \
  -i design/gemini/<task-id>/brief.md "Thực hiện brief đính kèm." > design/gemini/<task-id>/response.md
```
Nếu cờ `-i` không nhận file .md, chạy `gemini-api generate --help` để lấy đúng cú pháp (vd. `--stdin`) rồi chạy lại. Lỗi xác thực / hết quota → chuyển sang chế độ relay, không thử lại vòng lặp.

## Bước 2b: Chế độ relay (gói Pro)
Dừng lại và trả về cho điều phối viên **đúng khối sau** (điền đường dẫn thật), không làm tiếp bước 3:

```
TRẠNG THÁI: CHỜ GEMINI
Brief: design/gemini/<task-id>/brief.md
Chủ dự án làm một trong hai cách:
  A) Antigravity CLI (agy): mở terminal ở thư mục dự án, chạy `agy`, chọn model Gemini 4 Neon,
     gõ: "Đọc design/gemini/<task-id>/brief.md và ghi kết quả vào design/gemini/<task-id>/response.md"
  B) gemini.google.com: chọn model Neon, dán toàn bộ nội dung brief.md, copy câu trả lời
     dán vào file design/gemini/<task-id>/response.md
Xong thì nhắn: "Gemini xong <task-id>".
```

## Bước 3: Review và hợp nhất (sau khi có `response.md`)
1. Tách từng khối `<!-- file: ... -->` thành `design/mockups/<ten-man>.html`; khối `tokens` đối chiếu với `design/tokens.json`.
2. Review như một art director: đúng brief, đúng tokens, không "AI slop", đủ trạng thái, responsive. Chạy `scripts/contrast_check.py` của skill `design-he-thong` cho các cặp màu.
3. Sửa trực tiếp chỗ lệch (ưu tiên giữ ý tưởng hay của Gemini), ghi vào `design/DESIGN.md` mục "Cowork Gemini": phương án Gemini đề xuất, cái giữ, cái sửa và vì sao.
4. Nếu bản của Gemini kém nhiều: viết `brief-v2.md` nêu lỗi cụ thể và lặp lại (tối đa 2 vòng), sau đó tự hoàn thiện.
5. Báo cáo đầu ra bắt buộc như mọi task design (tokens, DESIGN.md, mockup, bảng tương phản), ghi rõ chế độ đã dùng.
