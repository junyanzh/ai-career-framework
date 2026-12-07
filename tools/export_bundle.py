#!/usr/bin/env python3
"""把工作區收成一份 JSON。這份檔含有個人資料時不可上傳到公開框架。"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path


def export_workspace(workspace: Path) -> dict:
    documents = []
    for path in sorted(p for p in workspace.rglob("*") if p.is_file()):
        relative = path.relative_to(workspace).as_posix()
        if relative.startswith(".git/"):
            continue
        content = path.read_text(encoding="utf-8")
        documents.append(
            {
                "logical_path": relative,
                "sha256": hashlib.sha256(content.encode("utf-8")).hexdigest(),
                "content": content,
            }
        )
    return {
        "bundle_version": "1.0.0",
        "schema_version": "1.0.0",
        "documents": documents,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="匯出工作區打包檔")
    parser.add_argument("workspace", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args(argv)
    bundle = export_workspace(args.workspace.resolve())
    args.output.write_text(json.dumps(bundle, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"已寫入 {args.output}，共 {len(bundle['documents'])} 份文件")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
