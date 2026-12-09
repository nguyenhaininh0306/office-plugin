---
name: github-phat-hanh
description: >
  This skill should be used when a department agent needs to push code, open or merge a pull request,
  tag a version, create a GitHub release or deploy, or when the user says "push code", "mở PR",
  "merge", "release", "deploy", "phát hành", "lên production".
metadata:
  version: "0.1.0"
---

# GitHub: push → PR → merge → release → deploy

Ưu tiên công cụ theo thứ tự: connector/MCP GitHub (nếu có) → `gh` CLI → `git`. Đọc `.department/config.md` để biết repo, nhánh chính, nơi deploy và chính sách duyệt.

## Kiểm tra kết nối
```bash
gh auth status && git remote -v
```
Nếu chưa đăng nhập: dừng phần GitHub, báo người dùng chạy `gh auth login` trên máy của họ (hoặc cấu hình token theo README plugin). Không bao giờ yêu cầu người dùng dán token vào chat.

## 1. Push nhánh (dev làm)
```bash
git fetch origin && git switch -c feat/T-xxx-slug origin/main   # hoặc nhánh chính trong config
git add -A && git commit -m "feat(scope): mô tả ngắn"
git push -u origin HEAD
```
Cấm: push thẳng nhánh chính, `--force` (chỉ cho phép `--force-with-lease` trên nhánh của chính mình khi rebase), commit secrets.

## 2. Pull Request (dev làm)
```bash
gh pr create --base main --title "feat(scope): ..." --body-file .department/pr-body.md --label "T-xxx"
```
Body PR dùng mẫu `references/pr-template.md`. Gắn reviewer nếu config có.

## 3. Merge (điều phối viên làm, sau khi PM GO)
Điều kiện: CI xanh + QC `APPROVED` + Tester `PASS` + PM `GO`.
```bash
gh pr checks <số PR> --watch
gh pr merge <số PR> --squash --delete-branch
```

## 4. Release
Mặc định dùng **release-please** (workflow mẫu `references/workflows/release.yml`): sau khi merge vào main, bot tự mở "Release PR" gom changelog theo Conventional Commits; merge Release PR → tự tạo tag `vX.Y.Z` + GitHub Release.
Thủ công (nếu không dùng release-please):
```bash
gh release create vX.Y.Z --target main --generate-notes --title "vX.Y.Z"
```
Semver: `fix` → patch, `feat` → minor, `feat!`/`BREAKING CHANGE` → major.

## 5. Deploy
Workflow mẫu `references/workflows/deploy.yml`: staging deploy tự động khi merge main; production deploy khi có GitHub Release được publish.
- Chính sách mặc định: `production_requires_owner_approval: true` → trước khi publish release production, hỏi người dùng một lần (phiên bản, thay đổi chính, link báo cáo QC/Test). Người dùng có thể đổi thành `false` trong config để tự động hoàn toàn.
- Nên bật GitHub Environment `production` với required reviewers để có thêm lớp bảo vệ.
- Sau deploy: chạy smoke test (Tester) trên URL thật; lỗi Blocker → đề xuất rollback (`gh release` bản trước / redeploy tag cũ) và hỏi người dùng.

## 6. Ghi nhận
Cập nhật `.department/board.md` mục Release: phiên bản, link PR, link release, link deploy, verdict QC/Tester/PM.

## Mẫu đi kèm
- `references/pr-template.md`
- `references/workflows/ci.yml`: lint, typecheck, test+coverage, build, E2E Playwright, audit
- `references/workflows/release.yml`: release-please
- `references/workflows/deploy.yml`: staging/production (mẫu Vercel, có ghi chú thay thế)
Khi khởi tạo dự án, sao chép vào `.github/` của repo và chỉnh theo stack.
