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
from drive_init_plan import CONFIG_TITLE, build_items, plan  # noqa: E402
from privacy_scan import scan  # noqa: E402
from verify_workspace import verify  # noqa: E402

PROMPT_FILES = [
    ROOT / "START-HERE.md",
    ROOT / "README.md",
    ROOT / "prompts" / "initialize-workspace.md",
]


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
        canonical = (ROOT / "prompts" / "bootstrap-prompt.txt").read_text(encoding="utf-8").strip()
        self.assertIn("在確認工作區屬於我", canonical)
        for path in PROMPT_FILES:
            matches = [chunk for chunk in fenced_prompts(path.read_text(encoding="utf-8")) if "在確認工作區屬於我" in chunk]
            self.assertEqual(matches, [canonical], path.name)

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
        existing = plan(items, set(), "workspace_id: ws-abc12345\n")
        self.assertEqual(existing["mode"], "existing_workspace")
        self.assertEqual(existing["create"], [])
        placeholder = plan(items, set(), "workspace_id: ws-replace-me\n")
        self.assertEqual(placeholder["mode"], "create_missing")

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


if __name__ == "__main__":
    unittest.main()
