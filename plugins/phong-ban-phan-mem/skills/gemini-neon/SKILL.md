---
name: gemini-neon
description: >
  This skill should be used by the designer agent (and by the coordinator / PM session) whenever a
  design task is handed to the designer, or when the user says "nhờ Gemini design", "dùng Gemini Neon",
  "cowork với Gemini", "gửi brief cho Gemini", "Gemini làm xong rồi", "tạo ảnh", "ảnh hero",
  "minh họa", "icon app", "Gemini vẽ ảnh". It defines how the designer
  co-works with Google Gemini 4 Neon: write a self-contained brief, get Gemini's design output
  and images (hero, illustrations, backgrounds, app icon) via Gemini image generation (automatically
  via API key, or through the owner's Gemini Pro account in relay mode), then review and integrate them.
metadata:
  version: "0.3.0"
---

# Cowork với Gemini 4 Neon

Designer (Claude) là **người chịu trách nhiệm** bản thiết kế; Gemini 4 Neon là **người vẽ thứ hai**. Claude viết brief, Gemini sinh phương án mockup **và tạo ảnh**, Claude review, chỉnh và hợp nhất vào `design/`.

## Chọn chế độ (kiểm tra theo thứ tự)

1. **Tự động (API key)**: chỉ khi lệnh `gemini-api whoami` chạy thành công (đã cài [gemini-api CLI](https://github.com/google-gemini/gemini-api-cli) và đã có API key AI Studio có bật billing). Tính tiền theo token, tách khỏi gói Gemini Pro.
2. **Relay qua gói Gemini Pro (mặc định)**: mọi trường hợp còn lại. Chủ dự án tự chạy Gemini bằng tài khoản Pro của mình; Claude **không** tự gọi `agy`, `gemini` hay mở trang Gemini, vì Google không cho công cụ bên thứ ba tự động dùng gói Pro cá nhân (có thể bị khóa tài khoản).

Không bao giờ hỏi, đọc, in hay ghi API key ra file trong repo.

## Bước 1: Viết brief (cả hai chế độ)
Tạo `design/gemini/<task-id>/brief.md`, **tự chứa** (Gemini không đọc được hội thoại này):
- Bối cảnh sản phẩm, người dùng, 3 tính từ cảm xúc, hướng thẩm mỹ đã chọn (theo skill `design-he-thong`).
- Yêu cầu màn hình: tóm tắt từ `docs/requirements/`, danh sách màn, trạng thái cần có (default/hover/focus/disabled/loading/empty/error/success).
- Ràng buộc: dán nội dung `design/tokens.json` nếu đã có (bắt buộc tuân thủ), luật chống "một màu", tương phản WCAG AA, breakpoint 360/768/1280/1920, light + dark.
- **Stack giao diện của dự án** (để mockup khớp với code FE sẽ viết). Lấy theo thứ tự: `.department/config.md` → `package.json` (cả `package.json` trong `apps/*`, `packages/*`, `frontend/`, `web/` nếu là monorepo) → file cấu hình (`tailwind.config.*`, `components.json` của shadcn/ui, `postcss.config.*`). Chỉ ghi vào brief tên và phiên bản chính của: framework (React, Next.js, Vue, Nuxt, Svelte, Angular…), CSS (Tailwind 3 hay 4, CSS Modules, styled-components, Sass…), thư viện component (shadcn/ui, Radix, MUI, Ant Design, Chakra, Mantine, Headless UI…), bộ icon (lucide-react, Phosphor, Heroicons…), animation (framer-motion/motion…), font đang nạp. **Không dán nguyên** `package.json`, lockfile hay mã nguồn, và không đưa biến môi trường, URL nội bộ hay khóa bí mật vào brief. Dự án chưa có code thì ghi stack dự kiến trong config, không có nữa thì ghi "Chưa chốt, dùng HTML + Tailwind".
- Đầu ra yêu cầu Gemini trả, **đúng định dạng**:
  - Mỗi màn một file HTML tĩnh tự chứa (Tailwind CDN được phép), bọc trong khối ```html có dòng đầu là `<!-- file: <ten-man>.html -->`. Bám theo stack ở trên: dự án dùng Tailwind thì dùng class Tailwind đúng phiên bản; có thư viện component thì dựng theo cấu trúc và tên component của thư viện đó (vd. ghi chú `<!-- shadcn: Card, Button variant="outline" -->` cạnh khối tương ứng); icon lấy đúng tên trong bộ icon của dự án.
  - Một khối ```json `tokens` nếu đề xuất token mới.
  - Một đoạn ngắn giải thích concept và lý do chọn màu.
- Mục **Ảnh cần tạo** nếu màn hình cần ảnh (xem Bước 1b). Không có thì ghi "Không có".

## Bước 1b: Ảnh cần tạo (Gemini tạo ảnh, Claude không tự vẽ ảnh)
Dùng khi thiết kế cần ảnh thật: ảnh hero, minh họa màn trống/lỗi/onboarding, ảnh nền, icon app, ảnh sản phẩm mẫu, avatar mẫu. **Không** dùng cho icon giao diện nhỏ (dùng bộ icon SVG như Lucide/Phosphor) và logo chính thức (cần vector, chủ dự án duyệt).

Liệt kê từng ảnh trong brief theo bảng, tối đa 6 ảnh mỗi vòng:

| Tên file | Dùng ở đâu | Tỷ lệ / kích thước | Prompt (tiếng Anh) |
|---|---|---|---|
| `hero-home.png` | Hero trang chủ, desktop | 16:9, ≥ 1920 px ngang | ... |

Quy tắc viết prompt:
- Viết tiếng Anh, theo cấu trúc: chủ thể + hành động/bố cục + phong cách (theo hướng thẩm mỹ đã chọn) + ánh sáng + **bảng màu bằng mã hex lấy từ `design/tokens.json`** + tỷ lệ khung.
- Luôn thêm: `no text, no letters, no watermark, no logos`. Chữ đặt bằng HTML, không nằm trong ảnh.
- Các ảnh cùng bộ dùng chung một câu mô tả phong cách để đồng bộ (vd. cùng "flat vector illustration, soft grain, 3-color palette #...").
- Cần nền trong suốt (icon, minh họa đặt trên nhiều nền): ghi `isolated on plain solid #FFFFFF background` vì Gemini không tạo nền trong suốt ổn định; ghi chú FE dùng `mix-blend-mode` hoặc tách nền sau.
- Không tạo ảnh người thật có thể nhận diện, nhân vật hay thương hiệu có bản quyền.

Ảnh lưu tại `design/gemini/<task-id>/images/<tên file>`.

## Bước 2a: Chế độ tự động
```bash
gemini-api generate -m gemini-4-neon --stream=false \
  --system "You are a senior product designer. Follow the brief exactly. Output only the requested blocks." \
  -i design/gemini/<task-id>/brief.md "Thực hiện brief đính kèm." > design/gemini/<task-id>/response.md
```
Nếu cờ `-i` không nhận file .md, chạy `gemini-api generate --help` để lấy đúng cú pháp (vd. `--stdin`) rồi chạy lại. Lỗi xác thực / hết quota → chuyển sang chế độ relay, không thử lại vòng lặp.
Ảnh: chạy `gemini-api --help` để lấy lệnh tạo ảnh (cần API key trả phí), tạo từng ảnh theo bảng ở Bước 1b và lưu đúng tên file. Nếu không có lệnh tạo ảnh, giữ phần ảnh ở chế độ relay.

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
Ảnh (nếu brief có mục "Ảnh cần tạo"): trên gemini.google.com chọn công cụ tạo ảnh,
  dán lần lượt từng prompt trong bảng, tải ảnh về và lưu đúng tên file vào
  design/gemini/<task-id>/images/ (ảnh nào chưa ưng thì bảo Gemini sửa tiếp trong cùng cuộc trò chuyện).
Xong thì nhắn: "Gemini xong <task-id>".
```
Nếu brief chỉ có ảnh (không cần mockup), bỏ dòng A/B và chỉ giữ phần ảnh.

## Bước 3: Review và hợp nhất (sau khi có `response.md`)
1. Tách từng khối `<!-- file: ... -->` thành `design/mockups/<ten-man>.html`; khối `tokens` đối chiếu với `design/tokens.json`.
2. Review như một art director: đúng brief, đúng tokens, đúng stack giao diện (class, component, icon có thật trong thư viện dự án; chỗ nào Gemini dùng component/icon không có thì đổi sang cái tương đương và ghi chú cho FE), không "AI slop", đủ trạng thái, responsive. Chạy `scripts/contrast_check.py` của skill `design-he-thong` cho các cặp màu.
3. Sửa trực tiếp chỗ lệch (ưu tiên giữ ý tưởng hay của Gemini), ghi vào `design/DESIGN.md` mục "Cowork Gemini": phương án Gemini đề xuất, cái giữ, cái sửa và vì sao.
3b. **Ảnh:** với từng dòng trong bảng ảnh, mở file và kiểm tra: đúng chủ thể, đúng bảng màu, đúng tỷ lệ, không có chữ hay watermark lạ, đủ độ phân giải (hero ≥ 1920 px ngang). Ảnh đạt → chép sang `design/assets/images/` (giữ tên) và thay placeholder trong mockup bằng đường dẫn đó. Ghi vào `design/DESIGN.md` mục "Ảnh": tên file, nơi dùng, alt text tiếng Việt, prompt đã dùng, ghi chú "tạo bằng Gemini". Ảnh thiếu hoặc không đạt → giữ placeholder có kích thước đúng, viết lại prompt cụ thể hơn trong `brief-v2.md`.
4. Nếu bản của Gemini kém nhiều: viết `brief-v2.md` nêu lỗi cụ thể và lặp lại (tối đa 2 vòng), sau đó tự hoàn thiện.
5. Báo cáo đầu ra bắt buộc như mọi task design (tokens, DESIGN.md, mockup, bảng tương phản), ghi rõ chế độ đã dùng.
