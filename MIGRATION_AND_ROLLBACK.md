# Personal Governance Generalization — Migration & Rollback Runbook

> **Status:** Candidate preparation only (`feat/generalize-personal-governance`). Live `GEMINI.md` (`3f64ddb`), `$HOME/.codex/AGENTS.md` (`0` bytes), `$HOME/.omp/agent/AGENTS.md`, host permissions, and live `v1` catalog remain **untouched** until explicit user authorization.
> **Supersession Note:** Splits the earlier single `AGENTS.base.md` proposal into per-harness deterministic outputs `AGENTS.codex.md` and `AGENTS.omp.md` (and intentionally omits root `AGENTS.md` to avoid unintended workspace auto-loading).

---

## 1. File-by-File Change Manifest & Rule Disposition

| File | Action | Rule / Ownership Disposition | Behavioral Guarantee |
|---|---|---|---|
| `COMMON_RULES.md` | **Add (SSOT)** | Single editable source for shared thinking/simplicity/surgical/goal execution, autonomy & Chinese escalation (`操作、原因、风险、建议`), mandatory 4-step AGC startup sequence, Superpowers + `workflow-routing` precedence, `resource-routing`, `review-routing`, GitHub-first rules. | Zero shared rules dropped; hardens startup sequence against skipped canonical reads, missing `--save`, and improvised reviewers (`Case E2-NEG-01`). |
| `overlays/antigravity.md` | **Add** | `Antigravity`-only rules (`Hydrogen High` `Model="inherit"/"flash"/"pro"`, `$HOME/.gemini/config/GEMINI.md` symlink SSOT, `$HOME/.gemini/config/skills/*` `<skills>` symlink avoidance override, `280K Auto Compact` best-effort safety-net note, `--harness agy`). | Preserves 100% of live Antigravity subagent tiering and recovery semantics. |
| `overlays/codex.md` | **Add** | `Codex`-only rules (`-s read-only`/`-s workspace-write`, `$CODEX_HOME/AGENTS.override.md > AGENTS.md`, `32 KiB` limit, `--harness codex`, `P1` interactive one-time `on-request` OMP review approval, unsupported Antigravity directive markers). | Enables global-first Codex governance with zero per-project `AGENTS.md` and zero permanent `.rules`. |
| `overlays/omp.md` | **Add** | `OMP`-only rules migrated from bespoke `$HOME/.omp/agent/AGENTS.md`: Coordinator/Primary + Mode B/C, Mode A Resolved Executor, mechanical Independent Reviewer suppression (`--no-context-files --no-rules --no-skills --no-tools --tools read,grep,glob`), unsupported Antigravity markers. | Preserves existing OMP 3-role separation cleanly under shared `COMMON_RULES.md`. |
| `scripts/assemble_entries.py` | **Add** | Deterministic stdlib assembler (`--write` / `--check`) with SHA-256 source headers and byte caps (`GEMINI.md <= 24 KiB`, `AGENTS.codex.md <= 28 KiB`, `AGENTS.omp.md <= 32 KiB`). | Prevents manual drift across derived entries. |
| `GEMINI.md` | **Modify (Generated)** | Deterministically generated from `COMMON_RULES.md` + `overlays/antigravity.md` (`8,004` B `<= 24 KiB`). | `$HOME/.gemini/config/GEMINI.md` symlink automatically picks up generalized SSOT upon merge. |
| `AGENTS.codex.md` | **Add (Generated)** | Deterministically generated from `COMMON_RULES.md` + `overlays/codex.md` (`8,140` B `<= 28 KiB`). | Source file for `$HOME/.codex/AGENTS.md` (with optional `agc adapter deploy` headroom under `32 KiB`). |
| `AGENTS.omp.md` | **Add (Generated)** | Deterministically generated from `COMMON_RULES.md` + `overlays/omp.md` (`8,428` B `<= 32 KiB`). | Source file for `$HOME/.omp/agent/AGENTS.md`. |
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
4. **Install Codex & OMP Global Entries:**
   ```bash
   # Codex global entry (previously 0 bytes)
   cp /Users/maziming/Coding/Prj_Review/AGENTS.codex.md "$HOME/.codex/AGENTS.md"
   # Optional: verify size/precedence via Config Adapter (keep existing ~/.codex/config.toml untouched)
   /Users/maziming/.local/bin/agc adapter locate --agent codex --scope global

   # OMP global entry (replaces bespoke 4,823 B entry with SSOT + OMP overlay)
   cp /Users/maziming/Coding/Prj_Review/AGENTS.omp.md "$HOME/.omp/agent/AGENTS.md"
   ```
   *(If desired for Codex managed-block CLI integration metadata, optionally run `agc adapter deploy --agent codex --scope global --confirm` after copying `AGENTS.codex.md`, checking that total bytes remain `<= 32 KiB`.)*
5. **Run Post-Deployment Live Acceptance:** Run bounded fresh-session verification in a disposable workspace for pure global-only Codex (`Q&A` + `dev`) and pure global-only OMP (`Q&A` + `dev` + independent `omp_review` isolation).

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

## 4. Complete Rollback Plan

If any post-activation issue occurs:
```bash
# 1. Revert Prj_Review PR on main (restores GEMINI.md symlink target & skill SHA-256s to 3f64ddb immediately)
git -C /Users/maziming/Coding/Prj_Review revert --no-edit <merge_sha>
git -C /Users/maziming/Coding/Prj_Review push origin main

# 2. Restore Codex global AGENTS.md (back to 0-byte baseline; or use `agc adapter restore` if adapter deploy was run)
cp "$HOME/.local/share/agc/backups/pre-personal-gov-generalization/codex_AGENTS.md.bak" "$HOME/.codex/AGENTS.md"

# 3. Restore OMP global AGENTS.md
cp "$HOME/.local/share/agc/backups/pre-personal-gov-generalization/omp_AGENTS.md.bak" "$HOME/.omp/agent/AGENTS.md"
```
All previously recorded `.agc/tasks/*.json` snapshots immediately become `governance_current: true` (`exit 0` on `agc load`) once `Prj_Review` `main` returns to `3f64ddb` hashes.
