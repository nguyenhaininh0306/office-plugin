---
name: cong-chat-luong
description: >
  This skill should be used by the qc and tester agents, or when the user asks to "kiểm tra chất lượng",
  "review PR", "test kỹ", "QA gate", "đủ điều kiện release chưa", to run the department's strict
  quality gate: static review checklist for QC, dynamic test checklist for Tester, severity rules
  and pass/fail criteria.
metadata:
  version: "0.1.0"
---

# Cổng chất lượng (strict)

Nguyên tắc: **không có bằng chứng = chưa đạt**. Mỗi mục phải ghi PASS / FAIL / N/A (kèm lý do) và bằng chứng (lệnh đã chạy, output tóm tắt, file:dòng, ảnh/trace).

## Mức độ lỗi
| Mức | Định nghĩa | Release? |
|---|---|---|
| Blocker | Crash, mất/hỏng dữ liệu, lỗ hổng bảo mật, build/CI đỏ, không thể dùng luồng chính | Chặn |
| Critical | AC chính không đạt, sai nghiệp vụ, sai tiền/số liệu | Chặn |
| Major | Thiếu test cho AC, a11y serious, hiệu năng dưới ngưỡng, lệch design rõ, lỗi ở trình duyệt/thiết bị hỗ trợ | Chặn |
| Minor | Lỗi nhỏ có cách vòng, UI lệch nhẹ | Cho phép nếu có issue theo dõi |
| Trivial | Typo, style | Cho phép |

## Phần QC (tĩnh): checklist đầy đủ ở `references/qc-checklist.md`
Tóm tắt nhóm: (1) Build & CI, (2) Truy vết yêu cầu, (3) Chất lượng code, (4) Bảo mật, (5) Hiệu năng, (6) Test & coverage, (7) UI/Design & a11y tĩnh, (8) Dữ liệu & migration, (9) Tài liệu & cấu hình, (10) Git & PR hygiene.

## Phần Tester (động): checklist đầy đủ ở `references/tester-checklist.md`
Tóm tắt nhóm: (1) Test case từ AC, (2) Chức năng, (3) E2E đa trình duyệt, (4) Responsive & thiết bị, (5) Accessibility, (6) Hiệu năng, (7) Bảo mật động, (8) Độ bền & lỗi mạng, (9) Hồi quy, (10) Dữ liệu & i18n.

## Ngưỡng mặc định (ghi đè trong `.department/config.md` nếu cần)
- Coverage dòng mới ≥ 80%, tổng không giảm.
- Lighthouse performance / accessibility / best-practices / SEO ≥ 90 (mobile).
- LCP ≤ 2.5s, INP ≤ 200ms, CLS ≤ 0.1.
- API p95 ≤ 300ms ở tải bình thường.
- axe: 0 vi phạm serious/critical.
- Dependency audit: 0 high/critical.

## Lệnh tham khảo (điều chỉnh theo stack trong config)
```bash
npm ci && npm run lint && npx tsc --noEmit && npm test -- --coverage && npm run build
npm audit --audit-level=high
npx playwright test --project=chromium --project=firefox --project=webkit --project="Mobile Chrome" --project="Mobile Safari"
npx lighthouse <url> --preset=desktop --output=json   # và bản mobile mặc định
gitleaks detect --no-banner   # nếu có cài
```
Nếu một công cụ chưa có, cài vào devDependencies (hỏi PM nếu thay đổi lớn) thay vì bỏ qua mục kiểm tra; nếu thực sự không chạy được thì ghi `BLOCKED` kèm lý do, không ghi PASS.

## Kết luận
- QC: `VERDICT: APPROVED` / `VERDICT: CHANGES_REQUESTED`.
- Tester: `VERDICT: PASS` / `VERDICT: FAIL`.
Chỉ đạt khi 0 lỗi Blocker/Critical/Major đang mở.
