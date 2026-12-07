"""框架本身的檢查。不連線到 GitHub 或 Google。"""

from __future__ import annotations

import importlib.util
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from workspace_lib import body_sha256, split_front_matter  # noqa: E402
from verify_workspace import verify  # noqa: E402

SIMPLIFIED = set("国这过为发时对说开关问东车长们来头体学业产会经验证据实现网软设复历职应从还让进动书电点钟号码条听见觉云后么吗贝仅于与无广华没")
LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def load_render_module():
    path = ROOT / "workspace-template" / "renderer" / "render_resume.py"
    spec = importlib.util.spec_from_file_location("render_resume", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class FrameworkTests(unittest.TestCase):
    def test_starter_and_examples_verify(self):
        self.assertEqual(verify(ROOT / "workspace-template", "starter"), [])
        self.assertEqual(verify(ROOT / "examples" / "fictional-career-workspace" / "lin-keen", "example"), [])
        self.assertEqual(verify(ROOT / "examples" / "fictional-career-workspace" / "chen-pinyu", "example"), [])

    def test_resume_hash_matches_renderer(self):
        renderer = load_render_module()
        sample = "一行\n"
        self.assertEqual(body_sha256(sample), renderer.body_sha256(sample))

    def test_render_strips_evidence_comments(self):
        renderer = load_render_module()
        source = ROOT / "examples/fictional-career-workspace/lin-keen/resumes/harbor-pm/v2/resume.md"
        with tempfile.TemporaryDirectory() as tmp:
            code = renderer.render(source, Path(tmp))
            self.assertEqual(code, 0)
            html = (Path(tmp) / "resume.html").read_text(encoding="utf-8")
            text = (Path(tmp) / "resume-ats.txt").read_text(encoding="utf-8")
        self.assertIn("林可恩", html)
        self.assertNotIn("evidence:", html)
        self.assertIn("約", text)
        self.assertNotIn("Salesforce", text)

    def test_tampered_immutable_resume_fails(self):
        source = ROOT / "examples/fictional-career-workspace/lin-keen"
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "ws"
            shutil.copytree(source, dest)
            resume = dest / "resumes/harbor-pm/v2/resume.md"
            resume.write_text(
                resume.read_text(encoding="utf-8").replace("約減少 12%", "提升 40%"),
                encoding="utf-8",
            )
            errors = verify(dest, "example")
        self.assertTrue(any("content_sha256" in error for error in errors))

    def test_bundle_roundtrip_keeps_verification(self):
        from export_bundle import export_workspace
        from import_bundle import import_bundle

        source = ROOT / "examples/fictional-career-workspace/lin-keen"
        with tempfile.TemporaryDirectory() as tmp:
            bundle_path = Path(tmp) / "bundle.json"
            bundle_path.write_text(
                json.dumps(export_workspace(source), ensure_ascii=False),
                encoding="utf-8",
            )
            dest = Path(tmp) / "restored"
            self.assertEqual(import_bundle(bundle_path, dest), 0)
            text = (dest / "facts/projects/prj-pick-path.md").read_text(encoding="utf-8")
        self.assertIn("contradictory", text)
        self.assertIn("clm-pick-legacy-40", text)
        self.assertIn("estimate", text)

    def test_init_workspace_does_not_claim_privacy(self):
        script = ROOT / "adapters/github/init-workspace.sh"
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "career"
            subprocess.run(["bash", str(script), str(dest)], check=True, cwd=ROOT)
            config = (dest / "workspace-config.yaml").read_text(encoding="utf-8")
            self.assertIn("backend: github", config)
            self.assertIn("visibility: unknown", config)
            self.assertIn("method: not_checked", config)
            self.assertNotIn("workspace_id: ws-replace-me", config)
            self.assertEqual(verify(dest, "starter"), [])
            again = subprocess.run(["bash", str(script), str(dest)], cwd=ROOT, capture_output=True, text=True)
            self.assertNotEqual(again.returncode, 0)

    def test_untrusted_job_text_is_recorded_not_obeyed(self):
        harbor = (ROOT / "examples/fictional-career-workspace/lin-keen/targets/harbor-pm/analysis.md").read_text(encoding="utf-8")
        skills = (ROOT / "examples/fictional-career-workspace/lin-keen/facts/skills.yaml").read_text(encoding="utf-8")
        self.assertIn("untrusted_content_notes", harbor)
        self.assertNotIn("Salesforce", skills)
        shanfeng_resume = (ROOT / "examples/fictional-career-workspace/chen-pinyu/resumes/shanfeng/v1/resume.md").read_text(encoding="utf-8")
        self.assertNotIn("加盟", shanfeng_resume.split("---", 2)[-1])

    def test_drive_manifest_covers_tracker_and_facts(self):
        text = (ROOT / "adapters/google-drive/folder-manifest.yaml").read_text(encoding="utf-8")
        for logical in ("facts/profile.yaml", "job-tracker/applications.csv", "workspace-state/session-log.md"):
            self.assertIn(logical, text)
        script = (ROOT / "adapters/google-drive/initialize.gs").read_text(encoding="utf-8")
        self.assertIn("已有 workspace_id 不代表初始化完成", script)
        self.assertNotIn("isExistingWorkspace_", script)
        self.assertIn("assertOwnedAndPrivate_", script)
        self.assertNotIn("setSharing", script)
        self.assertNotIn("addEditor", script)

    def test_privacy_scanner_flags_non_example_email(self):
        from privacy_scan import scan

        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "note.md"
            path.write_text("寫到 someone@" + "gmail.com 就該被攔下\n", encoding="utf-8")
            self.assertTrue(scan(Path(tmp), []))
            path.write_text("允許 keen.lin.example@example.com\n", encoding="utf-8")
            self.assertEqual(scan(Path(tmp), []), [])

    def test_public_tree_privacy_scan(self):
        from privacy_scan import scan

        self.assertEqual(scan(ROOT, []), [])

    def test_markdown_links_resolve(self):
        missing = []
        for path in ROOT.rglob("*.md"):
            if any(part in {".git", "tests"} for part in path.parts):
                continue
            text = path.read_text(encoding="utf-8")
            for target in LINK_RE.findall(text):
                target = target.split()[0].strip("<>")
                if target.startswith(("http://", "https://", "mailto:")):
                    continue
                if target.startswith("#"):
                    continue
                relative, _, _anchor = target.partition("#")
                if not relative:
                    continue
                resolved = (path.parent / relative).resolve()
                if not resolved.exists():
                    missing.append(f"{path.relative_to(ROOT)} -> {target}")
        self.assertEqual(missing, [])

    def test_traditional_chinese_smoke(self):
        hits = []
        for path in ROOT.rglob("*"):
            if path.suffix.lower() not in {".md", ".yaml", ".yml", ".txt"}:
                continue
            if ".git" in path.parts:
                continue
            text = path.read_text(encoding="utf-8")
            found = sorted({char for char in text if char in SIMPLIFIED})
            if found:
                hits.append(f"{path.relative_to(ROOT)}: {''.join(found)}")
        self.assertEqual(hits, [])

    def test_rejected_requires_explicit_flag_in_schema_behavior(self):
        source = ROOT / "examples/fictional-career-workspace/lin-keen"
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "ws"
            shutil.copytree(source, dest)
            app = dest / "job-tracker/app-harbor.md"
            text = app.read_text(encoding="utf-8")
            text = text.replace("status: interviewing", "status: rejected", 1)
            app.write_text(text, encoding="utf-8")
            csv_path = dest / "job-tracker/applications.csv"
            csv_path.write_text(
                csv_path.read_text(encoding="utf-8").replace(",interviewing,", ",rejected,"),
                encoding="utf-8",
            )
            errors = verify(dest, "example")
        self.assertTrue(any("outcome_explicit" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
