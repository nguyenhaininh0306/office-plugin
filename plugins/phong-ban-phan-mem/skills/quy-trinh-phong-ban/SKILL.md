---
name: quy-trinh-phong-ban
description: >
  This skill should be used when any department agent or the orchestrator needs the team's
  working agreement: roles (RACI), task board format, branch/commit conventions, handoff rules,
  severity definitions and the Definition of Ready / Definition of Done, or when the user asks
  "quy trình phòng ban", "definition of done", "ai làm gì".
metadata:
  version: "0.1.0"
---

# Quy trình làm việc của phòng ban

## Vai trò (RACI rút gọn)
| Việc | PM | BA | Designer | FE | BE | QC | Tester |
|---|---|---|---|---|---|---|---|
| Kế hoạch, chia việc, release go/no-go | **A/R** | C | C | C | C | C | C |
| Yêu cầu, user story, AC | A | **R** | C | C | C | C | C |
| Design system, UI/UX | A | C | **R** | C | | C | |
| API, DB, server | A | C | | C | **R** | C | C |
| Giao diện, client logic | A | C | C | **R** | C | C | C |
| Review code, cổng chất lượng | A | | C | | | **R** | C |
| Kiểm thử động, E2E, báo bug | A | C | | | | C | **R** |

## Board
File `.department/board.md`, mẫu ở `references/board-template.md`. Trạng thái: `TODO → IN_PROGRESS → IN_REVIEW (QC) → IN_TEST (Tester) → DONE` hoặc `BLOCKED`.

## Quy ước Git
- Nhánh: `feat/T-xxx-slug`, `fix/BUG-xxx-slug`, `chore/...`. Không làm trực tiếp trên `main`.
- Commit: Conventional Commits (`feat:`, `fix:`, `docs:`, `test:`, `refactor:`, `chore:`; `feat!:` cho breaking change).
- Mỗi PR nhỏ, một mục đích, mô tả liên kết task/AC, có checklist.

## Definition of Ready (trước khi dev bắt đầu)
- Có AC kiểm thử được (ID), có design (nếu có UI), có API contract (nếu có tích hợp).

## Definition of Done (bắt buộc để release)
1. Mọi AC liên quan có test tự động và đều pass.
2. CI xanh: lint, typecheck, unit, integration, E2E, build.
3. Coverage dòng mới ≥ 80% (tổng không giảm).
4. QC: `VERDICT: APPROVED`, 0 lỗi Blocker/Critical/Major.
5. Tester: `VERDICT: PASS`, 100% TC ưu tiên cao pass, hồi quy pass.
6. Accessibility: 0 vi phạm axe serious/critical. Lighthouse ≥ 90.
7. `npm audit` (hoặc tương đương) không còn lỗ hổng high/critical; không lộ secret.
8. Tài liệu cập nhật: README/CHANGELOG/API docs, biến môi trường mới.
9. PM: GO.

## Mức độ lỗi
Blocker > Critical > Major > Minor > Trivial (định nghĩa chi tiết trong skill `cong-chat-luong`). Chỉ Minor/Trivial được phép tồn tại khi release, và phải có issue theo dõi.
