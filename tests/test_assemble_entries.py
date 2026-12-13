from __future__ import annotations

import subprocess
import sys
from pathlib import Path
import tempfile
import shutil
import unittest

REPO_ROOT = Path(__file__).resolve().parent.parent


class TestAssembleEntries(unittest.TestCase):
    def test_check_matches_committed_derived_entries(self) -> None:
        proc = subprocess.run(
            [sys.executable, str(REPO_ROOT / "scripts" / "assemble_entries.py"), "--check"],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr or proc.stdout)
        self.assertIn("OK:", proc.stdout)

    def test_no_root_agents_md_collision(self) -> None:
        self.assertFalse((REPO_ROOT / "AGENTS.md").exists())
        for name in ("GEMINI.md", "AGENTS.codex.md", "AGENTS.omp.md"):
            self.assertTrue((REPO_ROOT / name).is_file(), f"Missing {name}")

    def test_size_caps_and_headroom(self) -> None:
        self.assertLessEqual((REPO_ROOT / "GEMINI.md").stat().st_size, 24 * 1024)
        self.assertLessEqual((REPO_ROOT / "AGENTS.codex.md").stat().st_size, 28 * 1024)
        self.assertLessEqual((REPO_ROOT / "AGENTS.omp.md").stat().st_size, 32 * 1024)

    def test_preserved_semantics_and_regression_guards(self) -> None:
        gemini = (REPO_ROOT / "GEMINI.md").read_text(encoding="utf-8")
        codex = (REPO_ROOT / "AGENTS.codex.md").read_text(encoding="utf-8")
        omp = (REPO_ROOT / "AGENTS.omp.md").read_text(encoding="utf-8")
        review_skill = (REPO_ROOT / "skills" / "review-routing" / "SKILL.md").read_text(encoding="utf-8")

        for doc in (gemini, codex, omp):
            self.assertIn("workflow-routing", doc)
            self.assertIn("review-routing", doc)
            self.assertIn("resource-routing", doc)
            self.assertIn("engineering-quality", doc)
            self.assertIn("mandatory 4-step startup sequence", doc)
            self.assertIn("--save", doc)
            self.assertIn("操作、原因、风险、建议", doc)

        self.assertIn("Hydrogen High", gemini)
        self.assertIn("280K Auto Compact", gemini)
        self.assertIn("Do NOT call `read_file` on `$HOME/.gemini/config/skills/*` symlinks", gemini)

        self.assertIn("P1", codex)
        self.assertIn("on-request", codex)
        self.assertIn("--harness codex", codex)
        self.assertIn("hydrogen_subagent_tiers", codex)

        self.assertIn("--no-context-files --no-rules --no-skills", omp)
        self.assertIn("Mode A (Resolved Executor)", omp)
        self.assertIn("Mode B/C", omp)
        self.assertIn("--harness omp", omp)

        self.assertIn("Never invoke an improvised or unmanifested reviewer CLI command", review_skill)

    def test_drift_detection_in_copy(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_root = Path(tmp) / "repo"
            shutil.copytree(REPO_ROOT, tmp_root, ignore=shutil.ignore_patterns(".git", "__pycache__"))
            (tmp_root / "GEMINI.md").write_text("drifted\n", encoding="utf-8")
            proc = subprocess.run(
                [sys.executable, str(tmp_root / "scripts" / "assemble_entries.py"), "--check"],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn("DRIFTED", proc.stdout + proc.stderr)


if __name__ == "__main__":
    unittest.main()
