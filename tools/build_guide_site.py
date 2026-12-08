#!/usr/bin/env python3
"""由 AI-CAREER-GUIDE.md 產生靜態頁與純文字。只使用標準函式庫。"""

from __future__ import annotations

import argparse
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "AI-CAREER-GUIDE.md"
HTML_PATH = ROOT / "docs" / "index.html"
TXT_PATH = ROOT / "docs" / "ai-career-guide.txt"

LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")


def render_inline(text: str) -> str:
    parts: list[str] = []
    index = 0
    for match in LINK_RE.finditer(text):
        parts.append(html.escape(text[index:match.start()]))
        label = html.escape(match.group(1))
        href = html.escape(match.group(2), quote=True)
        parts.append(f'<a href="{href}">{label}</a>')
        index = match.end()
    parts.append(html.escape(text[index:]))
    merged = "".join(parts)
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", merged)


def inline_text(text: str) -> str:
    plain = LINK_RE.sub(lambda match: f"{match.group(1)} ({match.group(2)})", text)
    return plain.replace("**", "")


def page(body: str, title: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="AI 職涯知識管理方法：事實與履歷分開、三種採用方式，以及給聊天 AI 的作業原則。">
<style>
body {{ font-family: "PingFang TC", "Noto Sans TC", "Microsoft JhengHei", sans-serif; line-height: 1.65; margin: 0; color: #1c1917; background: #faf7f2; }}
main {{ max-width: 46rem; margin: 0 auto; padding: 1.25rem 1rem 3rem; }}
h1 {{ font-size: 1.8rem; line-height: 1.3; }}
h2 {{ font-size: 1.35rem; margin-top: 2rem; border-top: 1px solid #e7e0d6; padding-top: 1rem; }}
h3 {{ font-size: 1.1rem; }}
a {{ color: #9a3412; }}
table {{ border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem; }}
th, td {{ border: 1px solid #e7e0d6; padding: 0.4rem 0.5rem; vertical-align: top; text-align: left; }}
th {{ background: #fff; }}
code, pre {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; }}
pre {{ background: #fff; border: 1px solid #e7e0d6; padding: 0.8rem; overflow-x: auto; white-space: pre-wrap; }}
.note {{ background: #fff7ed; border: 1px solid #fdba74; padding: 0.8rem 1rem; }}
</style>
</head>
<body>
<main>
<p class="note">這是方法說明。預期網址尚未部署，請不要把它當成已經可以開啟的網站。純文字版：<a href="ai-career-guide.txt">ai-career-guide.txt</a>。原始碼：<a href="https://github.com/junyanzh/ai-career-framework">junyanzh/ai-career-framework</a>。</p>
{body}
</main>
</body>
</html>
"""


def convert(markdown: str) -> tuple[str, str]:
    lines = markdown.replace("\r\n", "\n").split("\n")
    html_parts: list[str] = []
    text_parts: list[str] = []
    index = 0
    title = "AI 職涯知識管理指南"
    while index < len(lines):
        line = lines[index]
        if line.startswith("```"):
            index += 1
            block: list[str] = []
            while index < len(lines) and not lines[index].startswith("```"):
                block.append(lines[index])
                index += 1
            index += 1
            content = "\n".join(block)
            html_parts.append(f"<pre>{html.escape(content)}</pre>")
            text_parts.append(content)
            text_parts.append("")
            continue
        if line.startswith("|"):
            rows: list[str] = []
            while index < len(lines) and lines[index].startswith("|"):
                rows.append(lines[index])
                index += 1
            html_parts.append(table_html(rows))
            text_parts.extend(row for row in rows if not re.match(r"^\|\s*-+", row))
            text_parts.append("")
            continue
        if line.startswith("#"):
            level = len(line) - len(line.lstrip("#"))
            level = min(level, 3)
            label = line[level:].strip()
            if level == 1:
                title = label
            html_parts.append(f"<h{level}>{render_inline(label)}</h{level}>")
            text_parts.append(label)
            text_parts.append("")
            index += 1
            continue
        if re.match(r"^\d+\. ", line):
            items: list[str] = []
            while index < len(lines) and re.match(r"^\d+\. ", lines[index]):
                items.append(re.sub(r"^\d+\. ", "", lines[index]))
                index += 1
            html_parts.append("<ol>" + "".join(f"<li>{render_inline(item)}</li>" for item in items) + "</ol>")
            for number, item in enumerate(items, start=1):
                text_parts.append(f"{number}. {inline_text(item)}")
            text_parts.append("")
            continue
        if line.startswith("- "):
            items = []
            while index < len(lines) and lines[index].startswith("- "):
                items.append(lines[index][2:])
                index += 1
            html_parts.append("<ul>" + "".join(f"<li>{render_inline(item)}</li>" for item in items) + "</ul>")
            for item in items:
                text_parts.append(f"- {inline_text(item)}")
            text_parts.append("")
            continue
        if line.strip() == "":
            index += 1
            continue
        paragraph = [line]
        index += 1
        while index < len(lines) and lines[index].strip() and not lines[index].startswith(("#", "-", "|", "```")) and not re.match(r"^\d+\. ", lines[index]):
            paragraph.append(lines[index])
            index += 1
        joined = " ".join(part.strip() for part in paragraph)
        html_parts.append(f"<p>{render_inline(joined)}</p>")
        text_parts.append(inline_text(joined))
        text_parts.append("")
    html_doc = page("\n".join(html_parts), title)
    txt = "\n".join(text_parts).strip() + "\n"
    return html_doc, txt


def table_html(rows: list[str]) -> str:
    parsed = []
    for row in rows:
        cells = [cell.strip() for cell in row.strip().strip("|").split("|")]
        if cells and all(re.fullmatch(r":?-{3,}:?", cell) for cell in cells):
            continue
        parsed.append(cells)
    if not parsed:
        return ""
    head = "".join(f"<th>{render_inline(cell)}</th>" for cell in parsed[0])
    body = []
    for cells in parsed[1:]:
        body.append("<tr>" + "".join(f"<td>{render_inline(cell)}</td>" for cell in cells) + "</tr>")
    return "<table><thead><tr>" + head + "</tr></thead><tbody>" + "".join(body) + "</tbody></table>"


def build(source: Path = SOURCE, html_path: Path = HTML_PATH, txt_path: Path = TXT_PATH) -> None:
    html_doc, txt = convert(source.read_text(encoding="utf-8"))
    html_path.parent.mkdir(parents=True, exist_ok=True)
    html_path.write_text(html_doc, encoding="utf-8")
    txt_path.write_text(txt, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="由指南產生 HTML 與 TXT")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    html_doc, txt = convert(SOURCE.read_text(encoding="utf-8"))
    if args.check:
        if HTML_PATH.read_text(encoding="utf-8") != html_doc or TXT_PATH.read_text(encoding="utf-8") != txt:
            raise SystemExit("靜態頁與指南不一致，請重新執行 tools/build_guide_site.py")
        print("靜態頁與指南一致")
        return 0
    build()
    print(f"已寫入 {HTML_PATH}")
    print(f"已寫入 {TXT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
