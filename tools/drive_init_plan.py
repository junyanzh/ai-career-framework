#!/usr/bin/env python3
"""依 workspace-template 產生雲端硬碟清單，並計畫哪些檔該新建、哪些該略過。

這個計畫在本機執行。它不呼叫 Google。
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "workspace-template"
YAML_PATH = ROOT / "adapters" / "google-drive" / "folder-manifest.yaml"
JSON_PATH = ROOT / "adapters" / "google-drive" / "folder-manifest.json"

TITLES = {
    ".": "我的 AI 職涯工作區",
    "README.md": "工作區說明",
    "AGENTS.md": "AI 作業說明",
    "LICENSE": "授權",
    "SOURCE.md": "範本來源",
    "workspace-config.yaml": "工作區設定",
    "facts": "事實",
    "facts/README.md": "事實說明",
    "facts/profile.yaml": "個人基本資料",
    "facts/employment.yaml": "任職",
    "facts/skills.yaml": "技能",
    "facts/education.yaml": "學歷",
    "facts/certifications.yaml": "證照",
    "facts/open-questions.md": "待確認問題",
    "facts/projects": "專案",
    "facts/projects/README.md": "專案索引",
    "guidelines": "寫作規則",
    "guidelines/README.md": "寫作規則說明",
    "guidelines/resume-writing.md": "履歷寫作規則",
    "guidelines/confidentiality.md": "機密與對外界限",
    "guidelines/company-descriptions.md": "組織短介紹",
    "guidelines/regional-conventions.md": "地區習慣",
    "targets": "目標職缺",
    "targets/README.md": "目標職缺說明",
    "interview-prep": "面試準備",
    "interview-prep/README.md": "面試準備說明",
    "interview-prep/question-bank.md": "題庫說明",
    "job-tracker": "應徵追蹤",
    "job-tracker/README.md": "應徵追蹤說明",
    "job-tracker/applications.csv": "應徵試算表",
    "resumes": "履歷版本",
    "resumes/README.md": "履歷版本說明",
    "renderer": "呈現方式說明",
    "renderer/README.md": "呈現方式說明文件",
    "renderer/render_resume.py": "履歷轉檔腳本",
    "templates": "空白格式",
    "templates/README.md": "空白格式說明",
    "templates/examples": "欄位示範",
    "workspace-state": "交接狀態",
    "workspace-state/README.md": "交接說明",
    "workspace-state/current-state.md": "目前狀態",
    "workspace-state/decisions.md": "決定紀錄",
    "workspace-state/pending-actions.md": "待辦",
    "workspace-state/session-log.md": "變更紀錄",
    "archive": "歷史材料",
    "archive/README.md": "歷史材料說明",
}

CONFIG_TITLE = "工作區設定"


def kind_for(path: Path) -> str:
    if path.is_dir():
        return "folder"
    if path.name == "applications.csv":
        return "sheet"
    if path.suffix == ".py":
        return "file"
    return "doc"


def title_for(relative: str) -> str:
    if relative in TITLES:
        return TITLES[relative]
    name = Path(relative).name
    if relative.startswith("templates/examples/"):
        return f"欄位示範 {name}"
    if relative.startswith("templates/"):
        return f"空白格式 {name}"
    return name


def build_items() -> list[dict]:
    items = [{"logical_path": ".", "title": TITLES["."], "kind": "folder"}]
    paths = sorted(TEMPLATE.rglob("*"), key=lambda item: item.relative_to(TEMPLATE).as_posix())
    for path in paths:
        relative = path.relative_to(TEMPLATE).as_posix()
        if any(part in {"__pycache__", ".git"} for part in Path(relative).parts):
            continue
        if path.suffix == ".pyc":
            continue
        items.append(
            {
                "logical_path": relative,
                "title": title_for(relative),
                "kind": kind_for(path),
            }
        )
    items.append(
        {
            "logical_path": "_generated/index",
            "title": "工作區索引",
            "kind": "doc",
            "generated": True,
        }
    )
    return items


def dump_manifest(items: list[dict]) -> None:
    YAML_PATH.write_text(
        "# 由 tools/drive_init_plan.py --write 產生。請改標題對照後重新產生。\n"
        + yaml.safe_dump({"items": items}, allow_unicode=True, sort_keys=False),
        encoding="utf-8",
    )
    JSON_PATH.write_text(
        json.dumps({"items": items}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def load_committed() -> list[dict]:
    data = yaml.safe_load(YAML_PATH.read_text(encoding="utf-8"))
    return data["items"]


def assess_drive_access(access: str, owner_email: str, active_email: str, viewers: int, editors: int) -> dict:
    """與 initialize.gs 的 assertOwnedAndPrivate_ 使用同一套條件。"""
    problems = []
    if access != "PRIVATE":
        problems.append("分享不是私人")
    if viewers or editors:
        problems.append("有其他檢視者或編輯者")
    if active_email and owner_email and active_email.lower() != owner_email.lower():
        problems.append("擁有者不是目前登入者")
    return {"ok": not problems, "problems": problems}


def plan(items: list[dict], existing_titles: set[str], config_text: str | None = None) -> dict:
    """已有 workspace_id 也不代表初始化完成。只略過已存在的檔，其餘仍要建立。

    config_text 保留參數以便呼叫端傳入，但不再用來跳過整份清單。
    """
    del config_text
    create = []
    skip = []
    for item in items:
        if item["logical_path"] == ".":
            continue
        if item.get("generated"):
            create.append(item)
            continue
        if item["title"] in existing_titles:
            skip.append(item)
        else:
            create.append(item)
    return {"mode": "create_missing", "create": create, "skip": skip}


def main() -> int:
    parser = argparse.ArgumentParser(description="雲端硬碟初始化計畫")
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    items = build_items()
    if args.write:
        dump_manifest(items)
        print(f"已寫入 {len(items)} 項")
    if args.check:
        committed = load_committed()
        if committed != items:
            raise SystemExit("folder-manifest 與 workspace-template 不一致，請執行 --write")
        json_items = json.loads(JSON_PATH.read_text(encoding="utf-8"))["items"]
        if json_items != items:
            raise SystemExit("folder-manifest.json 與產生結果不一致")
        print("清單與範本一致")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
