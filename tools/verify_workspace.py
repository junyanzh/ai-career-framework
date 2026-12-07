#!/usr/bin/env python3
"""檢查職涯工作區的結構、結構描述、識別碼與履歷引用。"""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from workspace_lib import (
    EVIDENCE_RE,
    POST_SUBMIT_STATUSES,
    body_sha256,
    iter_ids,
    iter_refs,
    load_documents,
    validator_for,
)

REQUIRED_PATHS = [
    "README.md",
    "AGENTS.md",
    "workspace-config.yaml",
    "facts/README.md",
    "facts/profile.yaml",
    "facts/employment.yaml",
    "facts/skills.yaml",
    "facts/open-questions.md",
    "facts/projects/README.md",
    "guidelines/README.md",
    "guidelines/resume-writing.md",
    "targets/README.md",
    "interview-prep/README.md",
    "job-tracker/README.md",
    "job-tracker/applications.csv",
    "resumes/README.md",
    "renderer/README.md",
    "templates/README.md",
    "workspace-state/README.md",
    "workspace-state/current-state.md",
    "workspace-state/decisions.md",
    "workspace-state/pending-actions.md",
    "workspace-state/session-log.md",
    "archive/README.md",
]

CLAIM_PREFIXES = ("clm-", "prj-", "emp-")


def check_required(workspace: Path, errors: list[str]) -> None:
    for relative in REQUIRED_PATHS:
        if not (workspace / relative).is_file():
            errors.append(f"缺少必要檔案：{relative}")


def check_documents(workspace: Path, errors: list[str], profile: str) -> dict[str, dict]:
    by_id: dict[str, dict] = {}
    claims: dict[str, dict] = {}
    for path, data, body in load_documents(workspace):
        document_type = data.get("document_type")
        try:
            validator = validator_for(document_type)
        except KeyError:
            errors.append(f"{path}: 未知的 document_type {document_type}")
            continue
        for problem in sorted(validator.iter_errors(data), key=lambda item: list(item.path)):
            location = "/".join(str(part) for part in problem.path) or "(根)"
            errors.append(f"{path}: {location} {problem.message}")
        for identifier in iter_ids(data):
            if identifier in by_id:
                errors.append(f"識別碼重複 {identifier}：{by_id[identifier]['_path']} 與 {path}")
            else:
                by_id[identifier] = {"_path": str(path), **data}
        for key in ("claims", "superseded_claims"):
            for item in data.get(key) or []:
                if isinstance(item, dict) and isinstance(item.get("id"), str):
                    claims[item["id"]] = item
        if document_type == "application":
            check_application(path, data, errors)
        if document_type == "interview_case" and data.get("promote_to_fact") is True:
            errors.append(f"{path}: promote_to_fact 為 true，但 1.0.0 的例子與範本不應把潤飾故事直接升級成事實")
    for path, data, body in load_documents(workspace):
        if data.get("document_type") == "resume_version":
            check_resume(path, data, body, claims, errors, profile)
    for path, data, _body in load_documents(workspace):
        for ref in iter_refs(data):
            if ref not in by_id:
                errors.append(f"{path}: 引用了不存在的識別碼 {ref}")
    return claims


def check_application(path: Path, data: dict, errors: list[str]) -> None:
    status = data.get("status")
    if status in POST_SUBMIT_STATUSES:
        if data.get("submission_confirmed") is not True:
            errors.append(f"{path}: 狀態 {status} 需要 submission_confirmed: true")
        if not data.get("application_date"):
            errors.append(f"{path}: 狀態 {status} 需要 application_date")
    if status == "rejected" and data.get("outcome_explicit") is not True:
        errors.append(f"{path}: rejected 需要 outcome_explicit: true，不能靠推測")


def check_resume(
    path: Path,
    data: dict,
    body: str,
    claims: dict[str, dict],
    errors: list[str],
    profile: str,
) -> None:
    mentioned = EVIDENCE_RE.findall(body)
    declared = set(data.get("evidence_ids") or [])
    for evidence in mentioned:
        if evidence not in declared:
            errors.append(f"{path}: 本文引用 {evidence}，但 evidence_ids 沒有列出")
    if data.get("submission", {}).get("immutable") or data.get("content_sha256"):
        digest = body_sha256(body)
        recorded = data.get("content_sha256")
        if recorded != digest:
            errors.append(f"{path}: content_sha256 與本文不一致")
    if data.get("review_status") not in {"approved", "submitted"} and profile != "example":
        return
    if data.get("review_status") not in {"approved", "submitted"}:
        return
    if not mentioned:
        errors.append(f"{path}: 已核准的履歷每一個重點都應有 evidence 註記")
    for evidence in mentioned:
        claim = claims.get(evidence)
        if claim is None:
            errors.append(f"{path}: 找不到主張 {evidence}")
            continue
        verification = claim.get("verification") or {}
        status = verification.get("status")
        if status not in {"confirmed", "estimate"}:
            errors.append(f"{path}: 主張 {evidence} 的狀態是 {status}，不能用於已核准履歷")
        if verification.get("external_use") != "approved":
            errors.append(f"{path}: 主張 {evidence} 尚未允許對外")
        if verification.get("confidentiality") == "confidential":
            errors.append(f"{path}: 主張 {evidence} 標為機密，不能進入履歷")
        if status == "estimate":
            line = next((item for item in body.splitlines() if evidence in item), "")
            if "約" not in line:
                errors.append(f"{path}: 約數主張 {evidence} 的句子要保留「約」")


def check_tracker(workspace: Path, errors: list[str]) -> None:
    csv_path = workspace / "job-tracker" / "applications.csv"
    if not csv_path.is_file():
        return
    with csv_path.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    details: dict[str, dict] = {}
    for path, data, _body in load_documents(workspace / "job-tracker"):
        if data.get("document_type") == "application" and isinstance(data.get("id"), str):
            details[data["id"]] = data
    seen: set[str] = set()
    for row in rows:
        identifier = (row.get("id") or "").strip()
        if not identifier:
            errors.append("applications.csv 有空白編號")
            continue
        if identifier in seen:
            errors.append(f"applications.csv 編號重複：{identifier}")
        seen.add(identifier)
        detail = details.get(identifier)
        if detail is None:
            errors.append(f"applications.csv 的 {identifier} 沒有對應的 Markdown")
            continue
        if (row.get("status") or "").strip() != detail.get("status"):
            errors.append(f"{identifier}: CSV 狀態與 Markdown 不一致")
        if (row.get("kind") or "").strip() != detail.get("kind"):
            errors.append(f"{identifier}: CSV kind 與 Markdown 不一致")
        confirmed = (row.get("submission_confirmed") or "").strip().lower() == "true"
        if confirmed != bool(detail.get("submission_confirmed")):
            errors.append(f"{identifier}: submission_confirmed 兩邊不一致")
    for identifier in details:
        if identifier not in seen:
            errors.append(f"{identifier} 有 Markdown，但 CSV 沒有這一列")


def check_project_index(workspace: Path, errors: list[str], profile: str) -> None:
    if profile != "example":
        return
    index = workspace / "facts" / "projects" / "README.md"
    if not index.is_file():
        return
    text = index.read_text(encoding="utf-8")
    for path, data, _body in load_documents(workspace / "facts" / "projects"):
        if data.get("document_type") != "project_fact":
            continue
        identifier = data.get("id")
        if identifier and identifier not in text:
            errors.append(f"專案索引沒有列出 {identifier}")


def verify(workspace: Path, profile: str) -> list[str]:
    errors: list[str] = []
    check_required(workspace, errors)
    check_documents(workspace, errors, profile)
    check_tracker(workspace, errors)
    check_project_index(workspace, errors, profile)
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="檢查職涯工作區")
    parser.add_argument("workspace", type=Path)
    parser.add_argument("--profile", choices=("starter", "example"), default="starter")
    args = parser.parse_args(argv)
    workspace = args.workspace.resolve()
    if not workspace.is_dir():
        print(f"找不到工作區：{workspace}", file=sys.stderr)
        return 1
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    errors = verify(workspace, args.profile)
    if errors:
        print(f"{workspace} 有 {len(errors)} 個問題：")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"{workspace} 通過（{args.profile}）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
