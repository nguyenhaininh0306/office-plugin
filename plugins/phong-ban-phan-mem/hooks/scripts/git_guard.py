#!/usr/bin/env python3
"""PreToolUse hook: chặn các lệnh git nguy hiểm do agent chạy.

Chặn (exit 2, lý do ghi ra stderr để Claude đọc):
- git push --force / -f (cho phép --force-with-lease)
- git push lên main/master/production (trực tiếp)
- git push --delete / :main xóa nhánh chính
- gh repo delete
"""
import json
import re
import sys

PROTECTED = r"(main|master|production|release)"


def block(reason):
    sys.stderr.write(f"[phong-ban-phan-mem] Bị chặn: {reason}\n")
    sys.exit(2)


def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        sys.exit(0)
    cmd = (data.get("tool_input") or {}).get("command", "") or ""
    for part in re.split(r"&&|\|\||;|\n", cmd):
        p = part.strip()
        if re.search(r"\bgh\s+repo\s+delete\b", p):
            block("không được xóa repository. Hãy để người dùng tự làm.")
        if not re.search(r"\bgit\s+push\b", p):
            continue
        if re.search(r"(\s--force(?!-with-lease)\b|\s-f\b|\s\+\S+)", p):
            block("force push bị cấm. Dùng --force-with-lease trên nhánh riêng nếu thật cần.")
        if re.search(r"(--delete|\s-d\b)\s+.*\b" + PROTECTED + r"\b", p) or re.search(r"\s:" + PROTECTED + r"\b", p):
            block("không được xóa nhánh được bảo vệ.")
        if re.search(r"\s(HEAD:)?(refs/heads/)?" + PROTECTED + r"(\s|$)", p):
            block("không push thẳng lên nhánh chính. Tạo nhánh feat/fix và mở Pull Request.")
    sys.exit(0)


if __name__ == "__main__":
    main()
