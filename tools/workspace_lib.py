"""工作區檔案的讀取、結構描述與雜湊。"""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

FRONT_RE = re.compile(r"\A---\n(.*?)\n---\n", re.DOTALL)
EVIDENCE_RE = re.compile(r"<!--\s*evidence:\s*([a-z0-9-]+)\s*-->")

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_DIR = ROOT / "schemas"

SCHEMA_BY_TYPE = {
    "workspace_config": "workspace-config.schema.json",
    "profile": "profile.schema.json",
    "employment_list": "employment.schema.json",
    "skill_list": "skills.schema.json",
    "education_list": "learning.schema.json",
    "certification_list": "learning.schema.json",
    "project_fact": "project-fact.schema.json",
    "target": "target.schema.json",
    "job_analysis": "job-analysis.schema.json",
    "positioning": "positioning.schema.json",
    "application": "application.schema.json",
    "resume_version": "resume-version.schema.json",
    "interview_case": "interview.schema.json",
    "interview_question": "interview.schema.json",
}

POST_SUBMIT_STATUSES = {
    "applied",
    "recruiter_screening",
    "interviewing",
    "offer",
    "rejected",
}


def body_sha256(body: str) -> str:
    normalized = body.replace("\r\n", "\n").replace("\r", "\n")
    if not normalized.endswith("\n"):
        normalized += "\n"
    return hashlib.sha256(normalized.encode("utf-8")).hexdigest()


def split_front_matter(text: str) -> tuple[dict | None, str]:
    normalized = text.replace("\r\n", "\n").replace("\r", "\n")
    matched = FRONT_RE.match(normalized)
    if not matched:
        return None, normalized
    loaded = yaml.safe_load(matched.group(1))
    if loaded is None:
        loaded = {}
    if not isinstance(loaded, dict):
        raise ValueError("YAML 開頭必須是對應表")
    return loaded, normalized[matched.end() :]


def load_documents(workspace: Path) -> list[tuple[Path, dict, str]]:
    documents: list[tuple[Path, dict, str]] = []
    for path in sorted(workspace.rglob("*")):
        if not path.is_file():
            continue
        if path.suffix.lower() not in {".md", ".yaml", ".yml"}:
            continue
        if path.name == "README.md":
            continue
        text = path.read_text(encoding="utf-8")
        if path.suffix.lower() in {".yaml", ".yml"}:
            loaded = yaml.safe_load(text)
            data = loaded if isinstance(loaded, dict) else None
            body = ""
        else:
            data, body = split_front_matter(text)
        if not data or "document_type" not in data:
            continue
        documents.append((path, data, body))
    return documents


def _schema_store() -> dict:
    store = {}
    for path in SCHEMA_DIR.glob("*.json"):
        contents = json.loads(path.read_text(encoding="utf-8"))
        store[contents["$id"]] = contents
    return store


def validator_for(document_type: str) -> Draft202012Validator:
    filename = SCHEMA_BY_TYPE[document_type]
    schema = json.loads((SCHEMA_DIR / filename).read_text(encoding="utf-8"))
    store = _schema_store()
    try:
        from referencing import Registry, Resource

        registry = Registry().with_resources(
            [(key, Resource.from_contents(value)) for key, value in store.items()]
        )
        return Draft202012Validator(schema, registry=registry)
    except ImportError:
        from jsonschema import RefResolver

        resolver = RefResolver(schema["$id"], schema, store=store)
        return Draft202012Validator(schema, resolver=resolver)


def iter_ids(data: dict) -> list[str]:
    found: list[str] = []

    def take(value: object) -> None:
        if isinstance(value, str):
            found.append(value)

    if isinstance(data.get("id"), str):
        take(data["id"])
    for key in ("records", "skills", "claims", "superseded_claims", "requirements"):
        for item in data.get(key) or []:
            if isinstance(item, dict) and isinstance(item.get("id"), str):
                take(item["id"])
    return found


def iter_refs(data: dict) -> list[str]:
    refs: list[str] = []

    def take(value: object) -> None:
        if isinstance(value, str) and value:
            refs.append(value)

    for key in (
        "organization_id",
        "target_id",
        "application_id",
        "resume_version_id",
    ):
        take(data.get(key))
    for key in ("evidence_ids", "related_fact_ids", "related_interview_ids"):
        for item in data.get(key) or []:
            take(item)
    for item in data.get("requirements") or []:
        if isinstance(item, dict):
            for evidence in item.get("evidence_ids") or []:
                take(evidence)
    for item in data.get("skills") or []:
        if isinstance(item, dict):
            for evidence in item.get("evidence_ids") or []:
                take(evidence)
    return refs
