# Skill design cộng đồng nên cài thêm (tham khảo, tháng 12/2026)

Đây là mã của bên thứ ba: đọc SKILL.md và script trước khi cài. Số sao thay đổi liên tục, xem lại trên GitHub.

| Skill | Repo | Mạnh ở | Cài trong Claude Code |
|---|---|---|---|
| UI/UX Pro Max | github.com/nextlevelbuilder/ui-ux-pro-max-skill | Kho style + palette theo loại sản phẩm + font pairing; mạnh nhất về màu | `/plugin marketplace add nextlevelbuilder/ui-ux-pro-max-skill` rồi `/plugin install ui-ux-pro-max@ui-ux-pro-max-skill` |
| Impeccable | github.com/pbakaus/impeccable | Ngôn ngữ design chống "AI slop", lệnh `audit`, `critique`, `polish`, `bolder`, `quieter`, có tài liệu riêng về màu | `/plugin marketplace add pbakaus/impeccable` rồi `/plugin install impeccable@impeccable` |
| Taste Skill | github.com/Leonxlnx/taste-skill | Gu thiết kế cao cấp cho website, có cổng kiểm tra trên trình duyệt; bản experimental có 3 núm chỉnh (variance, motion, density) | `npx skills add https://github.com/Leonxlnx/taste-skill --skill "design-taste-frontend"` |
| Frontend Design (Anthropic) | github.com/anthropics/claude-code (plugins/frontend-design) | Skill chính thức, thẩm mỹ có chủ đích, tránh font/màu mặc định | `/plugin marketplace add anthropics/claude-plugins-official` rồi `/plugin install frontend-design@claude-plugins-official` |
| Hallmark | github.com/nutlope/hallmark | ~50 theme, mỗi theme có palette + typography riêng | `npx skills add nutlope/hallmark -g` |
| Emil Kowalski skills | github.com/emilkowalski/skills | Animation, micro-interaction | `npx skills add emilkowalski/skills` |
| Theme Factory (Anthropic) | github.com/anthropics/skills | 10 theme palette + font có sẵn | `npx skills add https://github.com/anthropics/skills --skill theme-factory` |
| Web Design Guidelines (Vercel) | github.com/vercel-labs/agent-skills | Audit UI 100+ luật (a11y, UX) – hợp cho QC | `npx skills add https://github.com/vercel-labs/agent-skills --skill web-design-guidelines` |

Gợi ý kết hợp: **UI/UX Pro Max** (chọn style + palette) → **Impeccable** hoặc **Taste** (nâng gu, chống generic) → **Emil Kowalski** (motion) → **Web Design Guidelines** (QC audit).
