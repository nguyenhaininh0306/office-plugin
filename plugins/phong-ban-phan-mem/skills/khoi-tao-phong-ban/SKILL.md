---
name: khoi-tao-phong-ban
description: >
  This skill should be used when the user wants to set up the software department for a project,
  e.g. "khởi tạo phòng ban", "setup dự án mới cho team agent", "kết nối repo GitHub", "cấu hình deploy",
  or when the pm skill finds no .department/config.md in the project.
metadata:
  version: "0.1.0"
---

# Khởi tạo phòng ban cho một dự án

## 1. Thu thập thông tin (AskUserQuestion, tối đa 4 câu, bỏ câu đã biết)
- Dự án mới hay repo có sẵn? (URL GitHub `owner/repo`)
- Loại sản phẩm & stack (gợi ý mặc định: Next.js + TypeScript + Tailwind + PostgreSQL/Prisma; hoặc giữ stack hiện có)
- Nơi deploy (Vercel / Netlify / Cloudflare / Docker-VPS / Fly.io / chưa cần)
- Production có cần người dùng duyệt trước không (khuyến nghị: Có)

## 2. Tạo cấu trúc trong repo
```
.department/
  config.md      # từ references/config-template.md, điền giá trị
  board.md       # từ skill quy-trinh-phong-ban/references/board-template.md
docs/requirements/  docs/api/
design/          # tokens.json, DESIGN.md, mockups/
qa/test-cases/  qa/reports/
tests/e2e/
.github/workflows/ci.yml, release.yml, deploy.yml   # từ skill github-phat-hanh
.github/pull_request_template.md
```
- Dự án mới: tạo repo bằng `gh repo create <owner>/<name> --private --source . --push` (hỏi người dùng public/private nếu chưa rõ).
- Thêm vào `CLAUDE.md` của repo một đoạn ngắn: "Dự án dùng plugin phong-ban-phan-mem; đọc .department/config.md trước khi làm."

## 3. Công cụ kiểm thử
Nếu là dự án JS/TS: cài devDependencies `@playwright/test @axe-core/playwright vitest @testing-library/react @vitest/coverage-v8 lighthouse` (điều chỉnh theo stack), tạo `playwright.config.ts` với các project chromium, firefox, webkit, Mobile Chrome, Mobile Safari.

## 4. Kết nối
- GitHub: kiểm tra `gh auth status`; hướng dẫn người dùng thêm secrets deploy (`gh secret set ...` do người dùng tự chạy, không nhận token qua chat).
- Figma: nếu người dùng có file Figma, nhắc kết nối connector Figma trong app Claude.
- Skill design cộng đồng: đề xuất cài theo `design-he-thong/references/skill-goi-y.md` (hỏi trước khi cài).

## 5. Commit khởi tạo
Tạo nhánh `chore/setup-department`, commit, mở PR. Báo người dùng những gì đã tạo và việc họ cần làm (secrets, Environment `production`, branch protection cho `main`: bắt buộc CI xanh + 1 review).
