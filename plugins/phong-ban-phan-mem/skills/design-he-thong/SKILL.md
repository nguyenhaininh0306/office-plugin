---
name: design-he-thong
description: >
  This skill should be used by the designer agent (or when the user asks to "thiết kế giao diện",
  "làm design system", "chọn bảng màu", "design đẹp hơn", "đừng một màu", "lấy design từ Figma")
  to produce distinctive, multi-color, accessible UI design: palettes, tokens, typography,
  layouts, motion, and Figma / Claude Design handoff.
metadata:
  version: "0.1.0"
---

# Design hệ thống: đẹp, có cá tính, không một màu

## 1. Chọn hướng thẩm mỹ trước khi vẽ
- Xác định: sản phẩm gì, cho ai, cảm xúc mong muốn (3 tính từ). Chọn **một** hướng rõ ràng (vd. editorial, neo-brutalism, glass/aurora, organic/earthy, retro-futurism, playful-pastel, luxury-dark, swiss-grid). Ghi lý do vào `design/DESIGN.md`.
- Nếu đã cài `ui-ux-pro-max`: dùng nó để gợi ý style + palette theo loại sản phẩm. Nếu có `design-taste-frontend` / `impeccable` / `hallmark`: dùng làm thước đo chống "AI slop". Xem danh sách skill gợi ý ở `references/skill-goi-y.md`.

## 2. Bảng màu nhiều sắc thái (luật chống "một màu")
Xây palette 3 tầng trong `design/tokens.json`:
1. **Primitive**: 1 màu thương hiệu + **2 màu nhấn (accent) khác họ** + 1 dải neutral có ánh màu (warm hoặc cool, không xám chết). Mỗi màu có thang 50–950 (dùng OKLCH để đều độ sáng).
2. **Semantic**: `bg`, `surface`, `surface-raised`, `text`, `text-muted`, `border`, `primary`, `accent-1`, `accent-2`, `success`, `warning`, `danger`, `info`, `focus-ring`.
3. **Component**: map semantic vào từng component.

Quy tắc phối:
- Chọn quan hệ màu có chủ đích: bổ túc chia tách (split-complementary), bộ ba (triadic) hoặc tương đồng + 1 điểm nhấn tương phản.
- Tỷ lệ 60 / 30 / 10 (nền – bề mặt/hỗ trợ – nhấn); accent thứ hai ≤ 5% để tạo điểm nhớ.
- Dùng màu để mã hóa ý nghĩa: mỗi khu vực/danh mục/biểu đồ có màu riêng nhất quán; trạng thái dùng semantic color, không dùng primary.
- Thêm chiều sâu: gradient mềm 2–3 điểm dừng, mesh/aurora nền ở hero, noise texture nhẹ, shadow có ánh màu thay vì đen.
- Dark mode thiết kế riêng (không đảo màu): giảm saturation accent 10–20%, nền không đen tuyệt đối.
- Cấm: nền trắng + một màu tím/xanh duy nhất; mọi card giống hệt nhau; gradient tím-xanh mặc định.

Kiểm tra bắt buộc: chạy `python3 "${CLAUDE_PLUGIN_ROOT}/skills/design-he-thong/scripts/contrast_check.py" design/tokens.json` (tokens cần khóa `semantic`, `semantic_dark`, `contrast_pairs`) (WCAG: 4.5:1 chữ thường, 3:1 chữ lớn/UI). Lỗi → chỉnh lightness trong OKLCH, giữ hue.

## 3. Typography
- Ghép 2 font có tương phản (display có cá tính + text dễ đọc), hỗ trợ đầy đủ tiếng Việt (kiểm tra dấu: "Hồ Chí Minh, Đà Nẵng, ưởng, ượt"). Gợi ý an toàn tiếng Việt: Be Vietnam Pro, Lexend, Plus Jakarta Sans, Fraunces, Playfair Display, Space Grotesk, Manrope, Montserrat. Tránh Inter/Roboto làm font chính trừ khi có lý do.
- Thang chữ theo tỷ lệ (1.25 hoặc 1.333), line-height 1.5 cho body, 1.1–1.2 cho heading.

## 4. Bố cục & chi tiết
- Lưới 4/8px, nhịp khoảng trắng rõ ràng; phá lưới có chủ đích ở hero/section nổi bật.
- Thứ bậc thị giác: mỗi màn có 1 điểm tập trung, 1 CTA chính.
- Đa dạng hình khối: kết hợp bento grid, tràn viền, chồng lớp, kích thước card khác nhau.
- Motion: 150–300ms, easing tự nhiên, micro-interaction cho hover/press/success; tôn trọng `prefers-reduced-motion`.
- Thiết kế đủ trạng thái: default, hover, focus-visible, active, disabled, loading (skeleton), empty (có minh họa + hướng dẫn), error, success.

## 5. Figma & Claude Design
- **Có link Figma**: dùng connector Figma: `get_design_context` (cấu trúc + code gợi ý), `get_variable_defs` (biến màu/spacing → tokens.json), `get_screenshot` (ảnh tham chiếu), `get_code_connect_map` (map component). Giữ nguyên tên biến Figma trong tokens.
- **Người dùng muốn duyệt trực quan / chỉnh tay**: đề xuất tạo bản thiết kế bằng Claude Design trong app Claude, sau đó xuất spec sang `design/`.
- **Không có hai cách trên**: dựng mockup HTML + Tailwind trong `design/mockups/` dùng đúng tokens, chụp ảnh màn hình ở 360/768/1280.

## 6. Tự review trước khi bàn giao
Chấm 1–5 từng mục: cá tính, phối màu, typography, thứ bậc, khoảng trắng, trạng thái, responsive, a11y. Mục nào < 4 thì sửa trước khi bàn giao.
