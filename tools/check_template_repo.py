#!/usr/bin/env python3
"""比對公開範本庫與本機 workspace-template。

判斷不寫死「庫還不存在」。每次都看 GitHub 回傳的 is_template、可見性、
檔案路徑與 TEMPLATE_COMMIT.txt。內容位元組不一致只回報差異，因為範本庫
要等框架合併後再跑發布流程才會更新。
"""

from __future__ import annotations

import argparse
import json
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "workspace-template"
REPO = "junyanzh/ai-career-workspace"
API = f"https://api.github.com/repos/{REPO}"
RAW_COMMIT = f"https://raw.githubusercontent.com/{REPO}/main/TEMPLATE_COMMIT.txt"


def local_paths() -> list[str]:
    paths = []
    for path in TEMPLATE.rglob("*"):
        relative = path.relative_to(TEMPLATE).as_posix()
        if any(part in {"__pycache__", ".git"} for part in Path(relative).parts):
            continue
        if path.suffix == ".pyc" or not path.is_file():
            continue
        paths.append(relative)
    return sorted(paths)


def evaluate(repo: dict, remote_paths: set[str], template_commit: str, expected_paths: list[str]) -> dict:
    problems = []
    if repo.get("private") is True or repo.get("visibility") not in {None, "public"}:
        problems.append("範本庫不是公開的")
    if repo.get("is_template") is not True:
        problems.append("is_template 不是 true")
    if repo.get("full_name") not in {None, REPO}:
        problems.append("儲存庫名稱不符")
    missing = [path for path in expected_paths if path not in remote_paths]
    if missing:
        problems.append("缺少檔案")
    commit = template_commit.strip()
    if len(commit) != 40 or any(char not in "0123456789abcdef" for char in commit):
        problems.append("TEMPLATE_COMMIT.txt 不是 Git 提交編號")
    return {
        "ok": not problems,
        "problems": problems,
        "missing": missing,
        "template_commit": commit,
        "remote_count": len(remote_paths),
    }


def _get(url: str) -> bytes:
    request = urllib.request.Request(url, headers={"User-Agent": "ai-career-framework", "Accept": "application/vnd.github+json"})
    with urllib.request.urlopen(request, timeout=30) as response:
        return response.read()


def fetch_live() -> dict:
    repo = json.loads(_get(API).decode("utf-8"))
    tree = json.loads(_get(f"{API}/git/trees/main?recursive=1").decode("utf-8"))
    remote_paths = {item["path"] for item in tree.get("tree", []) if item.get("type") == "blob"}
    commit = _get(RAW_COMMIT).decode("utf-8")
    result = evaluate(repo, remote_paths, commit, local_paths())
    result["is_template"] = repo.get("is_template")
    result["private"] = repo.get("private")
    result["truncated"] = bool(tree.get("truncated"))
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description="檢查公開範本庫")
    parser.add_argument("--live", action="store_true")
    args = parser.parse_args()
    if not args.live:
        print("加上 --live 才會讀取 GitHub。")
        return 0
    result = fetch_live()
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
