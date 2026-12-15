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

    def test_default_invocation_runs_check(self) -> None:
        proc = subprocess.run(
            [sys.executable, str(REPO_ROOT / "scripts" / "assemble_entries.py")],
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
        wf_skill = (REPO_ROOT / "skills" / "workflow-routing" / "SKILL.md").read_text(encoding="utf-8")

        for doc in (gemini, codex, omp):
            self.assertIn("workflow-routing", doc)
            self.assertIn("review-routing", doc)
            self.assertIn("resource-routing", doc)
            self.assertIn("engineering-quality", doc)
            self.assertIn("4-Step Mandatory Startup Sequence", doc)
            self.assertIn("selected_skills", doc)
            self.assertIn("Resolved Executor", doc)
            self.assertIn("Read-Only Independent Reviewer", doc)
            self.assertIn("never** expand native read-only permissions", doc)
            self.assertIn("do **not** impose `W1/W2/W3`", doc)
            self.assertIn("--save", doc)
            self.assertIn("操作、原因、风险、建议", doc)
            # Startup sequence placed before Section 1 Think Before Coding
            self.assertLess(
                doc.index("## Mandatory AGC Dynamic Governance Startup Sequence"),
                doc.index("## 1. Think Before Coding"),
            )

        self.assertIn("Hydrogen High", gemini)
        self.assertIn("280K Auto Compact", gemini)
        self.assertIn("never** relaxes or cancels", gemini)
        self.assertIn("Do NOT call `read_file` on `$HOME/.gemini/config/skills/*` symlinks", gemini)

        self.assertIn("P1", codex)
        self.assertIn("on-request", codex)
        self.assertIn("--harness codex", codex)
        self.assertIn("do not append a semantically duplicate `agc adapter deploy`", codex)
        self.assertIn("hydrogen_subagent_tiers", codex)

        self.assertIn("--no-context-files --no-rules --no-skills", omp)
        self.assertIn("Mode A (Resolved Executor)", omp)
        self.assertIn("Mode B/C", omp)
        self.assertIn("--harness omp", omp)

        self.assertIn("Never invoke an improvised or unmanifested reviewer CLI command", review_skill)
        self.assertIn("Under the active global governance entry", wf_skill)

    def test_drift_detection_in_copy(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_root = Path(tmp) / "repo"
            shutil.copytree(REPO_ROOT, tmp_root, ignore=shutil.ignore_patterns(".git", "__pycache__"))
            (tmp_root / "GEMINI.md").write_text("drifted\n", encoding="utf-8")
            proc = subprocess.run(
                [sys.executable, str(tmp_root / "scripts" / "assemble_entries.py")],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn("DRIFTED", proc.stdout + proc.stderr)

    def test_check_deployed_match_and_out_of_sync(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_dir = Path(tmp)
            agy_t = tmp_dir / "GEMINI.md"
            codex_t = tmp_dir / "AGENTS.codex.md"
            omp_t = tmp_dir / "AGENTS.omp.md"
            agy_t.write_text((REPO_ROOT / "GEMINI.md").read_text(encoding="utf-8"), encoding="utf-8")
            codex_t.write_text((REPO_ROOT / "AGENTS.codex.md").read_text(encoding="utf-8"), encoding="utf-8")
            omp_t.write_text((REPO_ROOT / "AGENTS.omp.md").read_text(encoding="utf-8"), encoding="utf-8")

            ok_proc = subprocess.run(
                [
                    sys.executable,
                    str(REPO_ROOT / "scripts" / "assemble_entries.py"),
                    "--check-deployed",
                    "--agy-target",
                    str(agy_t),
                    "--codex-target",
                    str(codex_t),
                    "--omp-target",
                    str(omp_t),
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(ok_proc.returncode, 0, ok_proc.stderr or ok_proc.stdout)
            self.assertIn("OK:", ok_proc.stdout)

            codex_t.write_text("stale\n", encoding="utf-8")
            drift_proc = subprocess.run(
                [
                    sys.executable,
                    str(REPO_ROOT / "scripts" / "assemble_entries.py"),
                    "--check-deployed",
                    "--agy-target",
                    str(agy_t),
                    "--codex-target",
                    str(codex_t),
                    "--omp-target",
                    str(omp_t),
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertNotEqual(drift_proc.returncode, 0)
            self.assertIn("OUT_OF_SYNC AGENTS.codex.md", drift_proc.stdout)

    def test_wp_eff_02a_on_demand_loading_and_deduplication_policies(self) -> None:
        rr = (REPO_ROOT / "skills" / "review-routing" / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("immediately before an actual independent review", rr)
        self.assertIn("not during normal task startup", rr)
        self.assertIn("already continuously in active context", rr)

        wr = (REPO_ROOT / "skills" / "workflow-routing" / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("on demand at the applicable stage", wr)
        self.assertIn("static cache marker", wr)
        self.assertIn("compaction, task or scope change, session switch, cross-harness handoff, drift, or uncertain continuity", wr)

        for protected_rel in (
            "COMMON_RULES.md",
            "overlays/antigravity.md",
            "overlays/codex.md",
            "overlays/omp.md",
            "GEMINI.md",
            "AGENTS.codex.md",
            "AGENTS.omp.md",
            "skills/review-routing/review-models.yaml",
        ):
            base_bytes = subprocess.check_output(
                ["git", "-C", str(REPO_ROOT), "show", f"main:{protected_rel}"],
            )
            cur_bytes = (REPO_ROOT / protected_rel).read_bytes()
            self.assertEqual(cur_bytes, base_bytes, f"Unexpected edit to {protected_rel}")


if __name__ == "__main__":
    unittest.main()
