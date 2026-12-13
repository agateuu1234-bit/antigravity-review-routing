## Harness Overlay — Codex CLI (`codex`)

- **Native Execution & Sandbox:** Use Codex CLI native execution and sandbox containment (`-s read-only` for inspection/Q&A, `-s workspace-write` for authorized edits; never weaken `$CODEX_HOME/config.toml` or bypass sandbox/approvals).
- **Precedence, Global-First Entry & Size Cap:** Codex loads `$CODEX_HOME/AGENTS.override.md` > `$CODEX_HOME/AGENTS.md` and ancestor-to-workspace `AGENTS.override.md` > `AGENTS.md` > `project_doc_fallback_filenames`, subject to `project_doc_max_bytes` (default `32 KiB`). Deploying generated `AGENTS.codex.md` at `$CODEX_HOME/AGENTS.md` provides shared global governance across projects without per-project `AGENTS.md`.
- **Active AGC Entry (`--harness codex`):** Read `/Users/maziming/.local/share/agc/current/skills/agc-integration/SKILL.md` and invoke `/Users/maziming/.local/bin/agc ... --harness codex` (applying `v0.5.1` read-only vs. `--save`/mutating permission handling in Section 4).
- **Independent Review (`P1` One-Time Approval):** Invoke `omp_review` (per `review-routing` + `review-models.yaml`) via interactive Codex `on-request` single-command human approval (`0` permanent `.rules`, `0` credential copy, `0` auth broker). OMP `--tools read,grep,glob` is tool-level read-only filtering, not OS filesystem isolation.
- **Explicitly Unsupported Antigravity Directives (Do Not Emulate):**
  - `hydrogen_subagent_tiers` (`Model="inherit"|"flash"|"pro"`): unsupported on Codex; use Codex native model/effort parameters.
  - `antigravity_builtin_tools` (`invoke_subagent`, `ro-reviewer` Antigravity agent): unsupported on Codex; use `omp_review` for read-only independent reviews.
  - `280K Auto Compact`: Antigravity-specific compaction threshold; compaction recovery on Codex remains best-effort via `agc load --state <snapshot> --harness codex` and durable project state.
