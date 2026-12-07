#!/usr/bin/env python3
"""把履歷 Markdown 轉成可列印的 HTML，以及給履歷系統讀取的純文字。

只依賴 PyYAML。不連網、不修改輸入檔。已凍結的版本也不會被這個腳本改寫；
它只會在你指定的輸出資料夾新增 HTML 與純文字。

本文雜湊的算法：把 front matter 之後的本文換成 LF、若結尾沒有換行就補上，
再計算 UTF-8 的 SHA-256。檢查程式使用同一套算法。
"""

from __future__ import annotations

import argparse
import hashlib
import html
import re
import sys
from pathlib import Path

import yaml

FRONT_RE = re.compile(r"\A---\n(.*?)\n---\n", re.DOTALL)
COMMENT_RE = re.compile(r"<!--.*?-->", re.DOTALL)

CSS = """
@page { size: A4; margin: 16mm; }
html { color-scheme: light; }
body {
  font-family: "Noto Sans TC", "PingFang TC", "Microsoft JhengHei", sans-serif;
  font-size: 11pt;
  line-height: 1.45;
  color: #1a1a1a;
  max-width: 180mm;
  margin: 0 auto;
  padding: 8mm 0;
}
h1 { font-size: 18pt; margin: 0 0 2mm; }
h2 { font-size: 12.5pt; margin: 5mm 0 1.5mm; border-bottom: 0.4pt solid #222; padding-bottom: 1mm; }
h3 { font-size: 11.5pt; margin: 3mm 0 1mm; }
p { margin: 0 0 1.5mm; }
ul { margin: 0 0 2mm; padding-left: 5mm; }
li { margin: 0 0 1mm; }
"""


def split_front_matter(text: str) -> tuple[dict, str]:
    normalized = text.replace("\r\n", "\n").replace("\r", "\n")
    matched = FRONT_RE.match(normalized)
    if not matched:
        raise SystemExit("履歷開頭需要一段 YAML，前後各一行 ---")
    data = yaml.safe_load(matched.group(1)) or {}
    if not isinstance(data, dict):
        raise SystemExit("履歷開頭的 YAML 必須是對應表")
    body = normalized[matched.end() :]
    return data, body


def body_sha256(body: str) -> str:
    normalized = body.replace("\r\n", "\n").replace("\r", "\n")
    if not normalized.endswith("\n"):
        normalized += "\n"
    return hashlib.sha256(normalized.encode("utf-8")).hexdigest()


def strip_comments(text: str) -> str:
    return COMMENT_RE.sub("", text)


def render_inline(text: str) -> str:
    escaped = html.escape(text.strip())
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", escaped)


def markdown_to_html(body: str) -> str:
    lines = strip_comments(body).split("\n")
    parts: list[str] = []
    in_list = False

    def close_list() -> None:
        nonlocal in_list
        if in_list:
            parts.append("</ul>")
            in_list = False

    for line in lines:
        if line.startswith("### "):
            close_list()
            parts.append(f"<h3>{render_inline(line[4:])}</h3>")
        elif line.startswith("## "):
            close_list()
            parts.append(f"<h2>{render_inline(line[3:])}</h2>")
        elif line.startswith("# "):
            close_list()
            parts.append(f"<h1>{render_inline(line[2:])}</h1>")
        elif line.startswith("- "):
            if not in_list:
                parts.append("<ul>")
                in_list = True
            parts.append(f"<li>{render_inline(line[2:])}</li>")
        elif line.strip() == "":
            close_list()
        else:
            close_list()
            parts.append(f"<p>{render_inline(line)}</p>")
    close_list()
    return "\n".join(parts)


def markdown_to_text(body: str) -> str:
    text = strip_comments(body)
    text = re.sub(r"\*\*(.+?)\*\*", r"\1", text)
    text = re.sub(r"^#{1,3} ", "", text, flags=re.M)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip() + "\n"


def build_html(title: str, body_html: str) -> str:
    return (
        "<!DOCTYPE html>\n"
        '<html lang="zh-Hant">\n'
        "<head>\n"
        '<meta charset="utf-8">\n'
        f"<title>{html.escape(title)}</title>\n"
        f"<style>{CSS}</style>\n"
        "</head>\n"
        "<body>\n"
        f"{body_html}\n"
        "</body>\n"
        "</html>\n"
    )


def render(markdown_path: Path, out_dir: Path) -> int:
    raw = markdown_path.read_text(encoding="utf-8")
    meta, body = split_front_matter(raw)
    title = str(meta.get("id") or "履歷")
    out_dir.mkdir(parents=True, exist_ok=True)
    html_path = out_dir / "resume.html"
    text_path = out_dir / "resume-ats.txt"
    html_path.write_text(build_html(title, markdown_to_html(body)), encoding="utf-8")
    text_path.write_text(markdown_to_text(body), encoding="utf-8")
    digest = body_sha256(body)
    print(f"已寫入 {html_path}")
    print(f"已寫入 {text_path}")
    print(f"本文 SHA-256：{digest}")
    recorded = meta.get("content_sha256")
    if recorded and recorded != digest:
        print("中繼資料的 content_sha256 與本文不一致。", file=sys.stderr)
        return 2
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="將履歷 Markdown 轉成 HTML 與純文字")
    parser.add_argument("markdown", type=Path, help="含 YAML 開頭的 resume.md")
    parser.add_argument(
        "--out-dir",
        type=Path,
        help="輸出資料夾，預設與 Markdown 同一層",
    )
    args = parser.parse_args(argv)
    out_dir = args.out_dir or args.markdown.parent
    return render(args.markdown, out_dir)


if __name__ == "__main__":
    raise SystemExit(main())
