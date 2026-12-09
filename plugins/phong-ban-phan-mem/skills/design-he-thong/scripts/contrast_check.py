#!/usr/bin/env python3
"""Kiểm tra tương phản WCAG cho design/tokens.json.

Cách dùng: python3 contrast_check.py design/tokens.json
tokens.json cần có khóa "contrast_pairs": [["text", "bg"], ["primary-fg", "primary"], ...]
và màu semantic dạng hex trong "semantic" (light) và tùy chọn "semantic_dark".
Thoát mã 1 nếu có cặp không đạt.
"""
import json
import sys


def hex_to_rgb(h):
    h = h.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]


def lum(rgb):
    def ch(c):
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(a, b):
    la, lb = lum(hex_to_rgb(a)), lum(hex_to_rgb(b))
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    with open(sys.argv[1], encoding="utf-8") as f:
        tokens = json.load(f)
    pairs = tokens.get("contrast_pairs", [["text", "bg"], ["text-muted", "bg"], ["text", "surface"]])
    failed = 0
    for mode in ("semantic", "semantic_dark"):
        colors = tokens.get(mode)
        if not colors:
            continue
        print(f"== {mode} ==")
        for pair in pairs:
            fg, bg = pair[0], pair[1]
            need = float(pair[2]) if len(pair) > 2 else 4.5
            if fg not in colors or bg not in colors:
                print(f"  SKIP {fg}/{bg}: thiếu màu")
                continue
            r = ratio(colors[fg], colors[bg])
            ok = r >= need
            failed += 0 if ok else 1
            print(f"  {'PASS' if ok else 'FAIL'} {fg} on {bg}: {r:.2f}:1 (cần {need}:1)")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
