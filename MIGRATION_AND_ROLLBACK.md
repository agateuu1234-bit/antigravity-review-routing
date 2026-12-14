# Personal Governance Generalization — Migration & Rollback Runbook

> **Status:** Candidate preparation only (`feat/generalize-personal-governance`). Live `GEMINI.md` (`3f64ddb`), `$HOME/.codex/AGENTS.md` (`0` bytes), `$HOME/.omp/agent/AGENTS.md`, host permissions, and live `v1` catalog remain **untouched** until explicit user authorization.
> **Supersession Note:** Splits the earlier single `AGENTS.base.md` proposal into per-harness deterministic outputs `AGENTS.codex.md` and `AGENTS.omp.md` (and intentionally omits root `AGENTS.md` to avoid unintended workspace auto-loading).

---

## 1. File-by-File Change Manifest & Rule Disposition

| File | Action | Rule / Ownership Disposition | Behavioral Guarantee |
|---|---|---|---|
| `COMMON_RULES.md` | **Add (SSOT)** | Places the Mandatory 4-step AGC startup sequence (with explicit domain classification, `selected_skills`, read-only snapshot permission boundary, non-dev `W`-tier boundary, Resolved Executor vs. Read-Only Reviewer separation) right at the top, followed by shared thinking/simplicity/surgical/goal rules, autonomy & Chinese escalation (`操作、原因、风险、建议`), Superpowers precedence, `resource-routing`, `review-routing`, GitHub-first rules. | Zero shared rules dropped; prevents skipped canonical reads, omitted `--save`, and improvised reviewers (`Case E2-NEG-01`). |
| `overlays/antigravity.md` | **Add** | `Antigravity`-only rules (`Hydrogen High` `Model="inherit"/"flash"/"pro"`, `$HOME/.gemini/config/GEMINI.md` symlink SSOT, `$HOME/.gemini/config/skills/*` `<skills>` symlink avoidance override, `280K Auto Compact` safety-net note explicitly retaining existing env config & Section 6 recovery requirements, `--harness agy`). | Preserves 100% of live Antigravity subagent tiering and recovery semantics. |
| `overlays/codex.md` | **Add** | `Codex`-only rules (`-s read-only`/`-s workspace-write`, `$CODEX_HOME/AGENTS.override.md > AGENTS.md`, `32 KiB` limit, `--harness codex`, `P1` interactive one-time `on-request` OMP review approval, avoiding duplicate `agc adapter deploy` managed blocks when `AGENTS.codex.md` already embeds canonical AGC instructions, unsupported Antigravity markers). | Enables global-first Codex governance without redundant managed blocks or permanent `.rules`. |
| `overlays/omp.md` | **Add** | `OMP`-only rules migrated from bespoke `$HOME/.omp/agent/AGENTS.md`: Coordinator/Primary + Mode B/C, Mode A Resolved Executor, mechanical Independent Reviewer suppression (`--no-context-files --no-rules --no-skills --no-tools --tools read,grep,glob`), unsupported Antigravity markers. | Preserves existing OMP 3-role separation cleanly under shared `COMMON_RULES.md`. |
| `scripts/assemble_entries.py` | **Add** | Deterministic stdlib assembler (`--write`, default `--check`, and `--check-deployed` SHA-256 live target check) with source headers and byte caps (`GEMINI.md <= 24 KiB`, `AGENTS.codex.md <= 28 KiB`, `AGENTS.omp.md <= 32 KiB`). | Prevents manual drift across derived entries and warns that `--write` does not auto-update Codex/OMP live global targets. |
| `GEMINI.md` | **Modify (Generated)** | Deterministically generated from `COMMON_RULES.md` + `overlays/antigravity.md` (`9,517` B `<= 24 KiB`). | `$HOME/.gemini/config/GEMINI.md` symlink automatically picks up generalized SSOT upon merge. |
| `AGENTS.codex.md` | **Add (Generated)** | Deterministically generated from `COMMON_RULES.md` + `overlays/codex.md` (`9,783` B `<= 28 KiB`). | Source file for `$HOME/.codex/AGENTS.md` (with optional headroom under `32 KiB`). |
| `AGENTS.omp.md` | **Add (Generated)** | Deterministically generated from `COMMON_RULES.md` + `overlays/omp.md` (`9,880` B `<= 32 KiB`). | Source file for `$HOME/.omp/agent/AGENTS.md`. |
| `skills/review-routing/review-models.yaml` | **Modify (`+7` lines)** | Adds static hint comment on `main_agent: Antigravity` and `author_independence` metadata (`cumulative_author_families`, `exclude_substantial_authors: true`, `preserve_budget_on_handoff: true`, `unknown_author_policy: block_independence_claim`). | Existing pools, models, tiers, priority order, and `omp_review` / `agy_review` invocations remain **100% unchanged**. |
| `skills/review-routing/SKILL.md` | **Modify (minimal)** | Replaces orchestrator-only `Antigravity` wording with `the active coordinator` (keeping `agy_review`/`antigravity_ultra` reviewer details intact), enforces cumulative `substantial_author_families` independence across handoffs, clarifies OMP primary vs. suppressed OMP reviewer, forbids unmanifested improvised reviewer commands before reading `review-models.yaml`. | Zero change to L1/L2/L3 criteria, PASS criteria, 3/6/8 budgets, escalation, or Astra rules. |
| `skills/workflow-routing/SKILL.md` | **Modify (minimal)** | Clarifies native auto-compaction (`e.g., Antigravity 280K Auto Compact`), parallel multi-agent worktree isolation, and cross-harness handoff state continuity (`--harness <target>`, cumulative author families, non-resetting `Review Budget`, SHA, single-writer relay). | Zero change to W1/W2/W3 stages, Superpowers override, TDD/verification defaults, or Section 6 invariants. |
| `skills/engineering-quality/SKILL.md`, `skills/resource-routing/SKILL.md`, `agents/ro-reviewer.md` | **Unchanged (`0` diff lines)** | Already harness-neutral or explicitly Antigravity `ro-reviewer` scoped. | Zero unintended changes. |
| `README.md`, `MIGRATION_AND_ROLLBACK.md`, `tests/test_assemble_entries.py` | **Modify / Add** | Documentation, migration/rollback runbook, and deterministic verification tests. | No runtime impact. |

---

## 2. Production Switching Procedure (Only When Explicitly Authorized by User)

1. **Schedule at a Safe Handoff Boundary:** Do **not** merge or swap global entries while an active Antigravity/Codex/OMP session is mid-turn or mid-package. Finish or checkpoint active work packages first so sessions do not mix old and new rules/hashes mid-stream.
2. **Back Up Existing Global Files Outside Git:**
   ```bash
   mkdir -p "$HOME/.local/share/agc/backups/pre-personal-gov-generalization"
   cp "$HOME/.codex/AGENTS.md" "$HOME/.local/share/agc/backups/pre-personal-gov-generalization/codex_AGENTS.md.bak"
   cp "$HOME/.omp/agent/AGENTS.md" "$HOME/.local/share/agc/backups/pre-personal-gov-generalization/omp_AGENTS.md.bak"
   ```
3. **Merge This Candidate PR (`feat/generalize-personal-governance` -> `main`):**
   - Antigravity activates immediately via the existing `$HOME/.gemini/config/GEMINI.md` symlink (verify `git -C /Users/maziming/Coding/Prj_Review status --short` is clean and `python3 scripts/assemble_entries.py --check` passes).
4. **Install Codex & OMP Global Entries & Verify Deployed Sync:**
   > **Important:** Running `assemble_entries.py --write` updates repository files (`GEMINI.md`, `AGENTS.codex.md`, `AGENTS.omp.md`) **only**—Codex (`$HOME/.codex/AGENTS.md`) and OMP (`$HOME/.omp/agent/AGENTS.md`) are regular files, **not** symlinks, and are **not** automatically updated when repo files change. Wait until a safe boundary, copy both files explicitly, and verify content hashes via `--check-deployed`. Because `AGENTS.codex.md` already embeds complete canonical AGC Integration instructions, do **not** run `agc adapter deploy` to append a duplicate managed block unless empirically needed.
   ```bash
   # Codex global entry (previously 0 bytes)
   cp /Users/maziming/Coding/Prj_Review/AGENTS.codex.md "$HOME/.codex/AGENTS.md"
   # Optional read-only precedence/cap inspection via existing Config Adapter (keep ~/.codex/config.toml untouched)
   /Users/maziming/.local/bin/agc adapter locate --agent codex --scope global

   # OMP global entry (replaces bespoke 4,823 B entry with SSOT + OMP overlay)
   cp /Users/maziming/Coding/Prj_Review/AGENTS.omp.md "$HOME/.omp/agent/AGENTS.md"

   # Verify all 3 live global entries match repo-generated SHA-256 digests
   python3 /Users/maziming/Coding/Prj_Review/scripts/assemble_entries.py --check-deployed
   ```
5. **Subsequent Edits to `COMMON_RULES.md` or `overlays/*.md`:** On any future PR editing rules/overlays, always run `--write` -> `--check` -> `unittest`, merge the PR cleanly, then explicitly re-copy `AGENTS.codex.md` & `AGENTS.omp.md` and run `assemble_entries.py --check-deployed` (keep existing `agc adapter deploy` unused unless needed).
6. **Run Post-Deployment Live Acceptance:** Run bounded fresh-session verification in a disposable workspace for pure global-only Antigravity (`E2-NEG-01` regression), Codex (`Q&A` + `dev` + `P1` review), and OMP (`Q&A` + `dev` + independent `omp_review` isolation).

---

## 3. Impact on Active Sessions & Existing `.agc/tasks/*.json` Snapshots

- **Running Antigravity Sessions:** Existing sessions that already loaded pre-merge `workflow-routing` / `review-routing` or `GEMINI.md` into context may continue up to their next compaction/handoff boundary, after which `agc load` will detect hash drift.
- **Expected `DRIFTED` (`exit 3`) on Existing Snapshots:** Modifying `skills/workflow-routing/SKILL.md` and `skills/review-routing/SKILL.md` changes their SHA-256 digests under `Prj_Review/skills/`. Existing pending/paused snapshots across workspace `.agc/tasks/*.json` (for example in `Prj_AGC/.agc/tasks/` and paused packages in other local project repos) will deterministically fail closed with **`exit 3` (`DRIFTED`)** on `agc load --state ...`, naming `workflow-routing` and `review-routing`.
- **Safe Drift Recovery (Preserving Authorization, Gates & Review Budget):**
  1. Never delete `PROJECT_STATUS.md`, `DECISION_LOG.md`, prior Review verdicts, or `Review Budget` counters.
  2. Confirm whether pending work should adopt the updated governance skills, then refresh **only** the advisory AGC task snapshot using authorized `agc resolve`:
     ```bash
     /Users/maziming/.local/bin/agc resolve --task-json '<existing task_id/work_class/domains/harness/workspace>' --save .agc/tasks/<task_id>.json
     ```
  3. Record cumulative `substantial_author_families`, prior `Review Budget` rounds used, and open findings in `PROJECT_STATUS.md` as authoritative before continuing.

---

## 4. Complete Rollback Plan (Local Emergency vs. Formal GitHub PR)

### A. Local Emergency Recovery (Immediate, Zero Direct Push to `main`)
Use when live behavior degrades and global entries must return to baseline immediately while avoiding direct pushes to `main`:
```bash
# 1. Restore Codex & OMP global entries from pre-migration backup
cp "$HOME/.local/share/agc/backups/pre-personal-gov-generalization/codex_AGENTS.md.bak" "$HOME/.codex/AGENTS.md"
cp "$HOME/.local/share/agc/backups/pre-personal-gov-generalization/omp_AGENTS.md.bak" "$HOME/.omp/agent/AGENTS.md"

# 2. Restore local Antigravity symlinked workspace cleanly at detached pre-migration baseline 3f64ddb
git -C /Users/maziming/Coding/Prj_Review switch --detach 3f64ddb5164f80b48131c6ed80b9b3ec22343f9c
```

### B. Formal GitHub Rollback PR (Restore Shared Repo State Cleanly)
Use a dedicated revert branch + PR to restore `main` via GitHub-first workflow (never default to direct `git push origin main`):
```bash
# Create isolated rollback worktree/branch from main, revert the merge commit, push branch, and open PR
git -C /Users/maziming/Coding/Prj_Review worktree add /tmp/prj-review-rollback -b revert/personal-gov-generalization main
git -C /tmp/prj-review-rollback revert --no-edit <merge_sha>
git -C /tmp/prj-review-rollback push -u origin revert/personal-gov-generalization
gh pr create -R agateuu1234-bit/antigravity-review-routing --base main --head revert/personal-gov-generalization \
  --title "revert: restore personal governance baseline 3f64ddb"
# Once merged via PR, switch live checkout back to synced main and remove the temporary worktree
```

### C. Snapshot `DRIFTED` Behavior After Rollback
- **Pre-migration snapshots (saved under `3f64ddb`):** Immediately return to `governance_current: true` (`exit 0` on `agc load`) once `Prj_Review` restores `3f64ddb` file hashes.
- **Post-migration snapshots (saved via `--save` under generalized `skills/` hashes):** Will deterministically report **`DRIFTED` (`exit 3`)** after rollback; re-resolve cleanly (`agc resolve --save ...`) on those packages while preserving original authorization, cumulative `substantial_author_families`, and `Review Budget`.
