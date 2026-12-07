"""初始化與範本發布的本機檢查。不呼叫 GitHub 或 Google。"""

from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from build_template_export import build_export  # noqa: E402
from check_template_repo import evaluate, local_paths  # noqa: E402
from drive_init_plan import CONFIG_TITLE, assess_drive_access, build_items, plan  # noqa: E402
from privacy_scan import scan  # noqa: E402
from verify_workspace import verify  # noqa: E402

SHORT_FILES = [ROOT / "START-HERE.md", ROOT / "README.md"]
LONG_FILES = [ROOT / "prompts" / "initialize-workspace.md"]


def fenced_prompts(text: str) -> list[str]:
    chunks = []
    marker = "```text"
    start = 0
    while True:
        begin = text.find(marker, start)
        if begin == -1:
            break
        body = text.find("\n", begin) + 1
        end = text.find("```", body)
        chunks.append(text[body:end].strip())
        start = end + 3
    return chunks


class OnboardingTests(unittest.TestCase):
    def test_bootstrap_prompt_is_identical(self):
        short = (ROOT / "prompts" / "bootstrap-prompt-short.txt").read_text(encoding="utf-8").strip()
        long = (ROOT / "prompts" / "bootstrap-prompt.txt").read_text(encoding="utf-8").strip()
        self.assertIn("ai-career-workspace/generate", short)
        self.assertNotIn("尚未上線", short)
        self.assertNotIn("範本庫尚未上線", long)
        self.assertIn("不要把舊文件裡", long)
        for path in SHORT_FILES:
            matches = [chunk for chunk in fenced_prompts(path.read_text(encoding="utf-8")) if "ai-career-workspace/generate" in chunk and "is_template" in chunk]
            self.assertEqual(matches, [short], path.name)
        for path in LONG_FILES:
            matches = [chunk for chunk in fenced_prompts(path.read_text(encoding="utf-8")) if "TEMPLATE_COMMIT.txt" in chunk]
            self.assertEqual(matches, [long], path.name)

    def test_docs_forbid_fork_as_private_workspace(self):
        for relative in ("START-HERE.md", "adapters/github/paths.md", "prompts/bootstrap-prompt.txt"):
            text = (ROOT / relative).read_text(encoding="utf-8")
            self.assertIn("Fork", text)
            self.assertNotIn("請 Fork", text)

    def test_template_export_is_clean(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "export"
            build_export(dest, "abc123")
            self.assertEqual((dest / "TEMPLATE_COMMIT.txt").read_text(encoding="utf-8").strip(), "abc123")
            self.assertFalse((dest / "examples").exists())
            self.assertTrue((dest / "LICENSE").is_file())
            self.assertEqual(verify(dest, "starter"), [])
            self.assertEqual(scan(dest, []), [])

    def test_drive_plan_skips_existing_and_real_workspace(self):
        subprocess.run([sys.executable, str(ROOT / "tools" / "drive_init_plan.py"), "--check"], check=True, cwd=ROOT)
        items = build_items()
        paths = {item["logical_path"] for item in items}
        self.assertIn("AGENTS.md", paths)
        self.assertIn("guidelines/resume-writing.md", paths)
        self.assertIn("templates/project-fact.md", paths)
        titles = {item["title"] for item in items}
        self.assertEqual(len(titles), len(items))
        partial = plan(items, {CONFIG_TITLE}, None)
        self.assertEqual(partial["mode"], "create_missing")
        self.assertTrue(all(item["title"] != CONFIG_TITLE for item in partial["create"]))
        self.assertTrue(any(item["title"] == "AI 作業說明" for item in partial["create"]))
        existing = plan(items, {CONFIG_TITLE}, "workspace_id: ws-abc12345\n")
        self.assertEqual(existing["mode"], "create_missing")
        self.assertTrue(any(item["title"] == "AI 作業說明" for item in existing["create"]))
        self.assertTrue(all(item["title"] != CONFIG_TITLE for item in existing["create"]))
        self.assertTrue(any(item.get("generated") for item in existing["create"]))

    def test_publish_script_stops_without_key(self):
        result = subprocess.run(
            ["bash", str(ROOT / "tools" / "publish_workspace_template.sh")],
            cwd=ROOT,
            capture_output=True,
            text=True,
            env={"PATH": "/usr/bin:/bin", "DEPLOY_KEY_FILE": ""},
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("未設定部署金鑰", result.stderr)
        self.assertNotIn("git@github.com", result.stderr + result.stdout)

    def test_drive_access_rules(self):
        self.assertTrue(assess_drive_access("PRIVATE", "me@example.com", "me@example.com", 0, 0)["ok"])
        self.assertFalse(assess_drive_access("ANYONE_WITH_LINK", "me@example.com", "me@example.com", 0, 0)["ok"])
        self.assertFalse(assess_drive_access("DOMAIN", "me@example.com", "me@example.com", 0, 0)["ok"])
        self.assertFalse(assess_drive_access("PRIVATE", "me@example.com", "me@example.com", 1, 0)["ok"])
        self.assertFalse(assess_drive_access("PRIVATE", "other@example.com", "me@example.com", 0, 0)["ok"])

    def test_template_evaluate_and_live_repo(self):
        expected = ["AGENTS.md", "facts/profile.yaml"]
        bad = evaluate({"is_template": False, "private": False, "visibility": "public", "full_name": "junyanzh/ai-career-workspace"}, set(), "a" * 40, expected)
        self.assertFalse(bad["ok"])
        good = evaluate(
            {"is_template": True, "private": False, "visibility": "public", "full_name": "junyanzh/ai-career-workspace"},
            set(expected),
            "a" * 40,
            expected,
        )
        self.assertTrue(good["ok"])
        from check_template_repo import fetch_live

        live = fetch_live()
        self.assertTrue(live["is_template"])
        self.assertFalse(live["private"])
        self.assertEqual(len(live["template_commit"]), 40)
        self.assertFalse(live["truncated"])
        self.assertEqual(live["missing"], [])
        script = (ROOT / "adapters" / "google-drive" / "initialize.gs").read_text(encoding="utf-8")
        self.assertNotIn("isExistingWorkspace_", script)
        self.assertIn("item.getId()", script)
        self.assertIn("ANYONE_WITH_LINK", script)
        self.assertIn("DOMAIN_WITH_LINK", script)
        self.assertIn("getViewers", script)
        self.assertIn("getEditors", script)
        self.assertGreater(len(local_paths()), 10)


if __name__ == "__main__":
    unittest.main()
