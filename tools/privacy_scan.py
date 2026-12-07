#!/usr/bin/env python3
"""掃描可公開的樹狀目錄，找出不該出現的秘密與非範例信箱。

這支工具不包含任何真實雇主名單。若你有私人的禁止詞，用 --extra-terms 指向一個不上傳的檔案。
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PHONE_RE = re.compile(r"(?<!\d)09\d{2}-?\d{3}-?\d{3}(?!\d)")
SECRET_RES = [
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"xox[baprs]-[A-Za-z0-9-]{10,}"),
]

SKIP_DIRS = {".git", "__pycache__", ".pytest_cache", ".venv", "venv"}


def scan(root: Path, extra_terms: list[str]) -> list[str]:
    findings: list[str] = []
    terms = [term.strip() for term in extra_terms if term.strip()]
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.suffix.lower() not in {".md", ".yaml", ".yml", ".txt", ".py", ".json", ".csv", ".gs", ".sh", ".cff"}:
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        for match in EMAIL_RE.finditer(text):
            address = match.group(0)
            if address.endswith("@example.com"):
                continue
            if address in {"git@github.com"} or address.endswith("@users.noreply.github.com"):
                continue
            findings.append(f"{path}: 非 example.com 信箱 {address}")
        if PHONE_RE.search(text):
            findings.append(f"{path}: 疑似手機號碼")
        for pattern in SECRET_RES:
            if pattern.search(text):
                findings.append(f"{path}: 疑似秘密 {pattern.pattern}")
        lowered = text.lower()
        for term in terms:
            if term.lower() in lowered:
                findings.append(f"{path}: 額外禁止詞")
    return findings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="隱私與秘密掃描")
    parser.add_argument("root", type=Path)
    parser.add_argument("--extra-terms", type=Path, help="一行一個禁止詞，不要提交這個檔")
    args = parser.parse_args(argv)
    extra: list[str] = []
    if args.extra_terms:
        extra = args.extra_terms.read_text(encoding="utf-8").splitlines()
    findings = scan(args.root.resolve(), extra)
    if findings:
        print("\n".join(findings))
        return 1
    print("隱私掃描沒有發現通用秘密或非範例信箱")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
