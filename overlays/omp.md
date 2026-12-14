## Harness Overlay — Oh My Pi (`omp`)

- **Global-First Entry:** Generated `AGENTS.omp.md` is the SSOT target for `$HOME/.omp/agent/AGENTS.md`, loaded automatically in normal `omp` sessions without requiring per-project `AGENTS.md` (and mechanically suppressed in independent read-only Reviewer runs).
- **Operational Roles:**
  1. **Coordinator / Primary Agent & Mode B/C (Unresolved / Partially Resolved Autonomous Worker):** For substantive tasks, unresolved child domains, scope/risk shifts, or state recovery, execute the `COMMON_RULES.md` 4-step startup sequence using canonical `/Users/maziming/.local/share/agc/current/skills/agc-integration/SKILL.md` and `/Users/maziming/.local/bin/agc ... --harness omp` via `bash` strictly within inherited authorization boundaries.
  2. **Mode A (Resolved Executor):** When parent delegation already provides resolved workflow, stage, canonical skill paths, and scope constraints, verify and follow that contract directly without re-classifying the entire project (re-resolve only on material scope shift or detected drift); never expand parent authorization.
  3. **Independent Reviewer Isolation (`omp_review`):** Read-only Reviewers (`invocations.omp_review` in `review-models.yaml`) mechanically suppress global/project context files, rules, and skills via `--no-context-files --no-rules --no-skills` and restrict tools via `--no-tools --tools read,grep,glob` (or `[]` in `text_only` mode). Independent Reviewers MUST NOT invoke AGC, MUST NOT enter development workflows, and NEVER request `bash`, write, edit, or delegation tools.
- **Explicitly Unsupported Antigravity Directives (Do Not Emulate):**
  - `hydrogen_subagent_tiers` (`Model="inherit"|"flash"|"pro"`): unsupported on OMP; use OMP native model/thinking settings (`--thinking`).
  - `antigravity_builtin_tools` (`invoke_subagent`, `ro-reviewer` Antigravity agent): unsupported on OMP; use configured OMP subagents or `omp_review` per `review-routing`.
  - `280K Auto Compact`: Antigravity-specific compaction threshold; compaction recovery on OMP remains best-effort via `agc load --state <snapshot> --harness omp` and durable project state.
