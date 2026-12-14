# antigravity-review-routing

Personal multi-agent governance rules (`COMMON_RULES.md` + thin per-harness overlays generating `GEMINI.md`, `AGENTS.codex.md`, and `AGENTS.omp.md`) and shared routing/quality skills (`skills/workflow-routing/`, `skills/review-routing/`, `skills/engineering-quality/`, `skills/resource-routing/`).

## Structure

```text
.
├── COMMON_RULES.md                        # Single editable SSOT for shared governance rules
├── overlays/
│   ├── antigravity.md                     # Antigravity-only subagent tiers, symlink override & 280K note
│   ├── codex.md                           # Codex sandbox, 32 KiB limit, P1 OMP approval & unsupported markers
│   └── omp.md                             # OMP Primary/Mode A/Mode B/C vs. suppressed read-only Reviewer
├── scripts/
│   └── assemble_entries.py                # Stdlib --write / --check / --check-deployed deterministic assembler
├── GEMINI.md                              # Generated entry for Antigravity (<= 24 KiB, symlinked globally)
├── AGENTS.codex.md                        # Generated entry source for Codex global ~/.codex/AGENTS.md
├── AGENTS.omp.md                          # Generated entry source for OMP global ~/.omp/agent/AGENTS.md
├── MIGRATION_AND_ROLLBACK.md              # Migration checklist, active-session/DRIFTED recovery & rollback
├── agents/
│   └── ro-reviewer.md                     # Read-only custom agy reviewer agent (excludeDefaultComponents, read_file-only)
├── skills/
│   ├── engineering-quality/
│   │   └── SKILL.md                       # Proportionate design, refactoring, test & verification practices
│   ├── workflow-routing/
│   │   └── SKILL.md                       # Adaptive workflow, durable state, handoff & parallel isolation
│   ├── resource-routing/
│   │   └── SKILL.md                       # Resource discovery, selection & authorization
│   └── review-routing/
│       ├── SKILL.md                       # Risk-based routing, cumulative independence, PASS criteria & limits
│       └── review-models.yaml             # Coordinator manifest (v1.8.2) for OMP and agy reviews
└── tests/
    └── test_assemble_entries.py           # Deterministic assembly, cap, semantic & drift unit tests
```

*(Note: This repository intentionally does NOT commit a root `AGENTS.md` so running Codex or OMP inside this repo does not load a project-level duplicate alongside `$CODEX_HOME/AGENTS.md` or `$HOME/.omp/agent/AGENTS.md`.)*

## Overview

- **`COMMON_RULES.md` + `overlays/*.md`**: Eliminates duplicated editable rule files. Enforces concise engineering discipline, mandatory 4-step AGC startup sequence (integration skill -> `--harness` resolve/load + `--save` snapshot -> read all returned canonical governance paths -> W-tier & manifest-backed review), Superpowers precedence under `workflow-routing`, `engineering-quality`, `review-routing`, and GitHub-first rules.
- **`skills/engineering-quality/SKILL.md`**: Applies proportionate KISS/YAGNI/DRY/SOLID design, boundary validation, behavior-focused testing, and complexity/maintainability checks within existing stages without adding new gates.
- **`skills/workflow-routing/SKILL.md`**: Classifies development tasks into **W1 (Fast)**, **W2 (Standard)**, or **W3 (Full)**; defines MUST/OPTIONAL stage gates, `SHOULD` engineering practices, Superpowers precedence, parallel multi-agent worktree isolation, cross-harness handoff state continuity, and durable Section 6 project state.
- **`skills/resource-routing/SKILL.md`**: Requires resource discovery before relevant planning/acquisition, fit-first reuse and authorization. The real resource inventory is private and local, not a repository file.
- **`skills/review-routing/SKILL.md`**: Routes reviews by risk, complexity, and verifiability across **L1 (Lightweight)**, **L2 (Deep)**, and **L3 (Flagship)** tiers; enforces cumulative actual `substantial_author_families` independence, manifest-backed read-only invocation (no improvised unmanifested reviewer commands), 3-round soft / 6-round automatic / 8-round maximum per-gate budgets (one user-authorized extension), and evidence-based resolution.
- **`agents/ro-reviewer.md`**: Defines the declarative `agy` read-only custom reviewer (`excludeDefaultComponents: true`, `inheritMcp: false`, `tools: [read_file]`), structurally excluding `run_command`, writes/edits, delegation, and workflows.
- **`skills/review-routing/review-models.yaml`**: Configures four subscription pools and fallback order (**L1/L2:** OpenCode Go → Codex → Kimi; **L3:** Codex Sol High → Antigravity Opus 5.5 High → Kimi; exceptional capability escalation: `codex_astra_max`) alongside `author_independence` metadata. OMP retains its strict overlay and `--no-context-files --no-rules --no-skills` reviewer suppression.

## Prerequisites & Verification

- **Antigravity** (`agy`), **Codex** (`codex`), and **Oh My Pi** (`omp`) CLIs installed and authenticated per existing subscription pools.
- Before modifying `COMMON_RULES.md` / `overlays/*.md`, re-generate and verify entries, then sync deployed Codex/OMP files and verify with `--check-deployed` (note `--write` does NOT auto-update `~/.codex/AGENTS.md` or `~/.omp/agent/AGENTS.md`, and Codex does not need an extra `agc adapter deploy` managed block when `AGENTS.codex.md` already embeds AGC instructions):
  ```bash
  python3 scripts/assemble_entries.py --write
  python3 scripts/assemble_entries.py --check
  python3 -m unittest discover -s tests -v
  # After merge at a safe boundary, explicitly copy Codex/OMP entries and verify hashes:
  python3 scripts/assemble_entries.py --check-deployed
  ```

## Local Installation (Symlink & Global Entry Sync)

See [MIGRATION_AND_ROLLBACK.md](./MIGRATION_AND_ROLLBACK.md) for full Antigravity symlink sync, Codex `~/.codex/AGENTS.md`, OMP `~/.omp/agent/AGENTS.md`, `.agc/tasks/*.json` drift recovery, and complete rollback instructions.

Before activation, maintain the owner-approved inventory at `~/.local/share/agent-governance/RESOURCE_INVENTORY.md` (directory mode `0700`, file mode `0600`, outside Git checkouts and cloud sync).

## Maintenance Workflow

- Develop changes on dedicated branches or worktrees (never commit directly to `main`, never switch branches in a live symlinked checkout) and merge via Pull Requests.
- Run `python3 scripts/assemble_entries.py --check && python3 -m unittest discover -s tests -v` plus applicable runtime preflight (`omp --version`, `agy --version`, `codex --version`).
- Never commit API keys, OAuth tokens, raw reviewer event captures, or local environment reports.
