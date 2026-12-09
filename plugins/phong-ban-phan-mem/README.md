# Phòng ban phần mềm (phong-ban-phan-mem)

Một phòng phát triển phần mềm gồm 7 agent. Bạn chỉ cần ra lệnh cho PM; PM lên kế hoạch, chia việc, review và quyết định release.

| Agent | Model | Vai trò |
|---|---|---|
| `pm` | Opus | Lập kế hoạch, giao việc, review, quyết định GO/NO-GO |
| `ba` | Sonnet | User story, acceptance criteria (Gherkin), luồng nghiệp vụ |
| `designer` | Sonnet | Design system nhiều màu, mockup, Figma / Claude Design |
| `frontend-dev` | Sonnet | Giao diện, test component, mở PR |
| `backend-dev` | Sonnet | API, DB, bảo mật, test integration, mở PR |
| `qc` | Sonnet | Cổng chất lượng tĩnh 10 nhóm, ký duyệt PR |
| `tester` | Sonnet | Test case, E2E Playwright đa trình duyệt, a11y, hiệu năng, bảo mật |

## Dùng trong Claude Code
```bash
/plugin marketplace add nguyenhaininh0306/office-plugin
/plugin install phong-ban-phan-mem@office-plugin
```
- **PM làm phiên chính (khuyến nghị)**: `claude --agent phong-ban-phan-mem:pm`. Bạn nói chuyện trực tiếp với PM (Opus) và PM tự giao việc cho các agent khác.
- Gọi đích danh: gõ `@` rồi chọn agent, vd. `@agent-phong-ban-phan-mem:qc review PR #12`.
- Xem/sửa agent: `/agents`.

## Skill
- `/pm <yêu cầu>`: lệnh chính, chạy toàn bộ quy trình PM → BA → Designer → FE/BE → QC → Tester → release.
- `/khoi-tao-phong-ban`: setup một repo (config, board, workflow CI/release/deploy, công cụ test).
- `/trang-thai-phong-ban`: PM báo cáo tiến độ, PR, bug, release.
- `quy-trinh-phong-ban`, `design-he-thong`, `cong-chat-luong`, `github-phat-hanh`: kiến thức nền các agent tự dùng.

## Luồng làm việc
```
Bạn ──lệnh──▶ PM (Opus) ──kế hoạch JSON──▶ Điều phối viên
  BA ─▶ Designer ─▶ Backend ∥ Frontend ─▶ PR ─▶ QC ─▶ Tester ─▶ (sửa lỗi ↺) ─▶ PM GO ─▶ merge ─▶ release ─▶ deploy
```
Ghi chú kỹ thuật: subagent không gọi được subagent khác, nên phiên chính đóng vai "cánh tay" của PM: phát việc đúng theo kế hoạch PM và đưa kết quả về cho PM review.

## Kết nối
- **GitHub**: cách ổn định nhất là `gh auth login` trên máy chạy agent. Plugin cũng khai báo GitHub MCP chính thức (`https://api.githubcopilot.com/mcp/`), cần biến môi trường `GITHUB_PERSONAL_ACCESS_TOKEN` (fine-grained token, quyền Contents, Pull requests, Issues, Actions, Workflows trên repo của bạn). Không dán token vào chat.
- **Figma**: plugin khai báo Figma MCP (`https://mcp.figma.com/mcp`); đăng nhập Figma khi được hỏi, hoặc bật connector Figma trong app Claude.
- **Deploy**: workflow mẫu dùng Vercel (secrets `VERCEL_TOKEN`, `VERCEL_ORG_ID`, `VERCEL_PROJECT_ID`); có ghi chú thay bằng Netlify, Cloudflare, Docker/VPS, Fly.io.

## An toàn
- Hook `git_guard` chặn force push, push thẳng `main/master/production`, xóa nhánh chính, xóa repo.
- Production mặc định cần bạn duyệt 1 lần (`production_requires_owner_approval: true` trong `.department/config.md`), đổi thành `false` nếu muốn tự động hoàn toàn.
- Nên bật branch protection cho `main` (bắt buộc CI xanh) và Environment `production` có required reviewers.

## Skill design cộng đồng gợi ý
Xem `skills/design-he-thong/references/skill-goi-y.md` (UI/UX Pro Max, Impeccable, Taste Skill, Frontend Design, Hallmark, Emil Kowalski, Theme Factory, Web Design Guidelines).
