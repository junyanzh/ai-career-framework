#!/usr/bin/env python3
"""把打包檔還原成資料夾，並核對每份文件的 SHA-256。"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path


def import_bundle(bundle_path: Path, dest: Path) -> int:
    bundle = json.loads(bundle_path.read_text(encoding="utf-8"))
    if bundle.get("bundle_version") != "1.0.0":
        print("不支援的 bundle_version", file=sys.stderr)
        return 1
    dest.mkdir(parents=True, exist_ok=True)
    if any(dest.iterdir()):
        print(f"目標不是空的：{dest}", file=sys.stderr)
        return 1
    for document in bundle["documents"]:
        content = document["content"]
        digest = hashlib.sha256(content.encode("utf-8")).hexdigest()
        if digest != document["sha256"]:
            print(f"雜湊不符：{document['logical_path']}", file=sys.stderr)
            return 1
        target = dest / document["logical_path"]
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")
    print(f"已還原 {len(bundle['documents'])} 份文件到 {dest}")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="還原工作區打包檔")
    parser.add_argument("bundle", type=Path)
    parser.add_argument("dest", type=Path)
    args = parser.parse_args(argv)
    return import_bundle(args.bundle, args.dest)


if __name__ == "__main__":
    raise SystemExit(main())
