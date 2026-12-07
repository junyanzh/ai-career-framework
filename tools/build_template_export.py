#!/usr/bin/env python3
"""把 workspace-template 收成可發布到範本庫的目錄。

不包含框架的 examples、tests、tools。不連線。
"""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "workspace-template"
SKIP_DIRS = {"__pycache__", ".git"}


def build_export(dest: Path, commit: str) -> None:
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True)
    for path in TEMPLATE.rglob("*"):
        relative = path.relative_to(TEMPLATE)
        if any(part in SKIP_DIRS for part in relative.parts):
            continue
        target = dest / relative
        if path.is_dir():
            target.mkdir(parents=True, exist_ok=True)
            continue
        if path.suffix == ".pyc":
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, target)
    (dest / "TEMPLATE_COMMIT.txt").write_text(commit.strip() + "\n", encoding="utf-8")
    forbidden = dest / "examples" / "fictional-career-workspace"
    if forbidden.exists():
        raise SystemExit("範本輸出不該含完整虛構人物工作區")


def main() -> int:
    parser = argparse.ArgumentParser(description="建立工作區範本輸出目錄")
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--commit", default="unknown")
    args = parser.parse_args()
    build_export(args.out, args.commit)
    print(f"已寫入 {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
