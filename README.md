# antigravity-review-routing

Shared Antigravity and Codex governance (`GEMINI.md` and its `AGENTS.md` symlink) and shared routing/quality skills (`skills/workflow-routing/`, `skills/review-routing/`, `skills/engineering-quality/`, `skills/resource-routing/`).

## Structure

```text
.
├── AGENTS.md                              # Native Codex entry → GEMINI.md
├── GEMINI.md                              # Two-layer reserved authority, engineering discipline & GitHub-first rules
├── agents/
│   ├── ceo-coordinator.md                 # Optional Antigravity Orca Path B CEO agent (excludes native subagents/workflows)
│   └── ro-reviewer.md                     # Read-only custom agy reviewer agent (excludeDefaultComponents, read_file-only)
└── skills/
    ├── engineering-quality/
    │   └── SKILL.md                       # Proportionate design, refactoring, test & verification practices
    ├── workflow-routing/
    │   └── SKILL.md                       # Worker/standalone workflow routing, brainstorming split & durable state
    ├── resource-routing/
    │   └── SKILL.md                       # Pool delegation, continuous authorization & private-inventory routing
    └── review-routing/
        ├── SKILL.md                       # Risk-based routing, Worker-initiated loop, PASS criteria & bounded recovery
        └── review-models.yaml             # Review manifest for text and visual reviews
```

## Overview

- **`GEMINI.md`**: Establishes minimal sufficient governance: Owner/CEO Reserved Authority + Worker Default Autonomy, Continuous Authorization (including default business-project delivery and minimum-necessary independent-reviewer sharing for personal and business projects with authorized Reviewers in `review-models.yaml`), autonomous CEO post-`BLOCKED` technical disposition within approved scope, engineering discipline, and routing pointers.
- **`skills/engineering-quality/SKILL.md`**: Applies proportionate KISS/YAGNI/DRY/SOLID design, boundary validation, behavior-focused testing, and maintainability checks without extra gates.
- **`skills/workflow-routing/SKILL.md`**: (`V2.3.1`) Routes engineering work into **W1 (Fast)**, **W2 (Standard)**, or **W3 (Full)** (with proportionate W1/W2 experiment classification) for Workers and standalone executors while retaining Coordinator management/acceptance duties; prioritizes autonomous parallel dispatch of independent work packages within existing resource/pool/quota/security/quality constraints; separates Product vs. Technical brainstorming; reinforces stage boundaries; allows equivalent whole-branch Final + Pre-PR review reuse; includes minimal Orca authorization-wait compatibility; permits autonomous post-`BLOCKED` independent-unit reorganization within approved scope with anti-evasion boundaries; defines complete Worker delivery loops and compact durable state/compaction recovery.
- **`skills/resource-routing/SKILL.md`**: (`V1.2.1`) Separates general pool/authorization and default-reuse principles from local `RESOURCE_INVENTORY.md` (facts, priorities, reusable UI toolchains) and `review-models.yaml`; enforces reserved-pool Orca delegation.
- **`skills/review-routing/SKILL.md`**: (`V2.4.0`) Routes **L1/L2/L3** text reviews and UI **Product Experience Reviews**; supports Worker-initiated routine review loops under cumulative independence, unified §5 reporting, single temporary-outage recovery, unified `8`-round hard cap with progressive `R1–R8` Coordinator intervention, autonomous post-`BLOCKED` technical disposition, legacy-allowance preservation (no new migration exceptions), and standalone `6+2`.
- **`agents/ceo-coordinator.md`**: Defines the optional declarative `agy` CEO/Coordinator agent (`excludeDefaultComponents: true`, `inheritMcp: false`, excluding native subagents, `run_workflow`, `swarm`, and `call_mcp_tool`) for Orca Path B orchestration and Run handover; does not affect normal Antigravity Workers or force Path B globally.
- **`agents/ro-reviewer.md`**: Defines the declarative `agy` read-only custom reviewer (`excludeDefaultComponents: true`, `inheritMcp: false`, `tools: [read_file]`), structurally excluding `run_command`, writes/edits, delegation, and workflows.
- **`skills/review-routing/review-models.yaml`**: (`1.9.1`) Configures subscription pools and fallback order (**L1/L2:** OpenCode Go → Kimi → Codex, **L3:** Antigravity Opus 5.5 High → Kimi → Codex Sol High; sole exceptional L3 escalation: `codex_astra_max` on `gpt-6.3-astra / max`; visual route: `codex_astra_visual`).

## Prerequisites

- **Antigravity** (CLI / IDE / App)
- **`omp`** (`oh-my-pi` CLI) installed and authenticated with at least one configured subscription quota pool (`omp usage`, `omp models <provider> --json`)
- **`agy`** (Antigravity CLI) for Opus fallback; confirm the authorized subscription account, configured Claude model entitlement and subscription-only billing without paid overages, regardless of tier.

## Local Installation (Symlink Sync)

Keep `~/.gemini/config/skills/engineering-quality`, `~/.gemini/config/skills/workflow-routing`, `~/.gemini/config/skills/review-routing`, `~/.gemini/config/skills/resource-routing`, and `~/.gemini/config/agents` as real directories (so directory-scanning loaders do not skip symlinked directories). Symlink the skills and custom agents before linking `GEMINI.md`:

```bash
REPO_DIR="$(pwd)"

mkdir -p "$HOME/.gemini/config/skills/engineering-quality" "$HOME/.gemini/config/skills/workflow-routing" "$HOME/.gemini/config/skills/review-routing" "$HOME/.gemini/config/skills/resource-routing" "$HOME/.gemini/config/agents"
ln -sfn "$REPO_DIR/skills/engineering-quality/SKILL.md" "$HOME/.gemini/config/skills/engineering-quality/SKILL.md"
ln -sfn "$REPO_DIR/skills/workflow-routing/SKILL.md" "$HOME/.gemini/config/skills/workflow-routing/SKILL.md"
ln -sfn "$REPO_DIR/skills/resource-routing/SKILL.md" "$HOME/.gemini/config/skills/resource-routing/SKILL.md"
ln -sfn "$REPO_DIR/skills/review-routing/SKILL.md" "$HOME/.gemini/config/skills/review-routing/SKILL.md"
ln -sfn "$REPO_DIR/skills/review-routing/review-models.yaml" "$HOME/.gemini/config/skills/review-routing/review-models.yaml"
ln -sfn "$REPO_DIR/agents/ceo-coordinator.md" "$HOME/.gemini/config/agents/ceo-coordinator.md"
ln -sfn "$REPO_DIR/agents/ro-reviewer.md" "$HOME/.gemini/config/agents/ro-reviewer.md"
ln -sfn "$REPO_DIR/GEMINI.md" "$HOME/.gemini/config/GEMINI.md"
```

Keep the owner-approved local inventory at `~/.local/share/agent-governance/RESOURCE_INVENTORY.md` (outside Git and cloud sync, dir `0700`, file `0600`) for live subscription facts, execution-pool ranking, and reusable UI toolchain references; stage any release updates per Codex activation below before switching live, and never commit populated inventories, private state, or credentials. Tier changes within the approved Antigravity pool need only inventory reconciliation, not a governance release.

### Codex activation and rollback

Before advancing the live symlinked checkout, record the actual live `HEAD` commit (of currently approved `main`), back up existing entries (including `RESOURCE_INVENTORY.md`, any pre-existing Codex profiles/entries/symlinks, and empty files), prepare local inventory updates without changing the active inventory prematurely, check [Codex instruction precedence](https://developers.openai.com/codex/guides/agents-md/) and [skill collisions](https://developers.openai.com/codex/skills/), stop if a nonempty home `AGENTS.override.md` or collision exists, complete isolated verification without interrupting active sessions, and confirm in-flight sessions are at a safe handoff point. Only after owner approval and PR merge, advance the live canonical path on approved `main` together with the prepared inventory (Antigravity links update cleanly; with Codex destinations clear, create symlinks):

```bash
home="${CODEX_HOME:-$HOME/.codex}"
mkdir -p "$home" "$HOME/.agents/skills" &&
ln -s "$PWD/AGENTS.md" "$home/AGENTS.md" &&
for name in workflow-routing review-routing engineering-quality resource-routing; do
  ln -s "$PWD/skills/$name" "$HOME/.agents/skills/$name" || break
done
```

Keep native Superpowers and Orca intact. Optional CEO runtime preference (`ceo.config.toml` setting `[agents] enabled = false`) is strictly a local-only file outside this repo (e.g., `~/.codex/ceo.config.toml`) activated ONLY via explicit `codex -p ceo` after verifying keys locally; it is a soft runtime preference (not an OS lock), grants no CEO role (`GEMINI.md`), and does not replace `resource-routing` Execution pools. Verify all symlink targets and test ordinary execution vs. dispatched CEO/Worker work in clean sessions. Existing sessions may retain older instructions.

On rollback, revert **every release commit merged since the recorded pre-activation baseline (newest first)** via protected-branch PR (treating that prior baseline strictly as comparison reference, preserving unrelated subsequent commits), verify link targets before restoring pre-activation backups while preserving unrelated dated inventory facts recorded after activation (removing only newly created files/links/fragment sections), verify fresh Codex and Antigravity sessions against the restored baseline, and leave unrelated settings, permissions, and context thresholds intact.

## Maintenance Workflow

- Keep the live symlinked checkout on approved `main`; develop and review governance changes in a separate worktree or clone outside the live path (preserving `AGENTS.md -> GEMINI.md`, delivering via PRs). Supply draft governance files strictly as staged passive data copies outside the worktree so Coordinator and Reviewer sessions never auto-load unapproved `AGENTS.md`/`GEMINI.md`.
- Run applicable runtime preflight when modifying `review-models.yaml` (`omp --version`, `omp usage`, `omp models <provider> --json`; `agy --version`, `agy models`, `agy agents`).
- Never commit API keys, OAuth tokens, raw reviewer event captures, or private inventory files.