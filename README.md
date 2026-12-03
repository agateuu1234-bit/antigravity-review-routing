# antigravity-review-routing

Global Antigravity governance rules (`GEMINI.md`) and shared routing/quality skills (`skills/workflow-routing/`, `skills/review-routing/`, `skills/engineering-quality/`).

## Structure

```text
.
├── GEMINI.md                              # Global engineering principles, governance links & GitHub-first rules
├── agents/
│   └── ro-reviewer.md                     # Read-only custom agy reviewer agent (excludeDefaultComponents, read_file-only)
└── skills/
    ├── engineering-quality/
    │   └── SKILL.md                       # Proportionate design, refactoring, test & verification practices
    ├── workflow-routing/
    │   └── SKILL.md                       # Adaptive workflow routing (W1/W2/W3 stages, gates & practices)
    └── review-routing/
        ├── SKILL.md                       # Risk-based routing, PASS criteria, escalation & round limits
        └── review-models.yaml             # Coordinator manifest (v1.8.1) for OMP and agy reviews
```

## Overview

- **`GEMINI.md`**: Enforces concise engineering discipline, sets Superpowers as methodology with `workflow-routing` governing stage selection and overrides, applies `engineering-quality`, routes all required independent reviews through `review-routing`, and preserves GitHub-first rules.
- **`skills/engineering-quality/SKILL.md`**: Applies proportionate KISS/YAGNI/DRY/SOLID design, boundary validation, behavior-focused testing, and complexity/maintainability checks within existing stages without adding new gates.
- **`skills/workflow-routing/SKILL.md`**: Classifies development tasks into **W1 (Fast)**, **W2 (Standard)**, or **W3 (Full)**; defines MUST/OPTIONAL stage gates, `SHOULD` engineering practices, dynamic escalation without budget resets, and Superpowers precedence.
- **`skills/review-routing/SKILL.md`**: Routes reviews by risk, complexity, and verifiability across **L1 (Lightweight)**, **L2 (Deep)**, and **L3 (Flagship)** tiers; enforces heterogeneous model families, read-only review policy, 3-round soft / 6-round automatic / 8-round maximum per-gate budgets (one user-authorized extension), and evidence-based resolution.
- **`agents/ro-reviewer.md`**: Defines the declarative `agy` read-only custom reviewer (`excludeDefaultComponents: true`, `inheritMcp: false`, `tools: [read_file]`), structurally excluding `run_command`, writes/edits, delegation, and workflows.
- **`skills/review-routing/review-models.yaml`**: Configures four subscription pools and fallback order (**L1/L2:** OpenCode Go → Codex → Kimi; **L3:** Codex Sol High → Antigravity Opus 5.5 High → Kimi; exceptional capability escalation: `codex_astra_max`). OMP retains its strict overlay; `agy` runs `--agent ro-reviewer` in plan/sandbox mode with coordinator-supplied file paths, `read_file`-only `stream-json` auditing, and explicitly documented CLI limitations.

## Prerequisites

- **Antigravity** (CLI / IDE / App)
- **`omp`** (`oh-my-pi` CLI) installed and authenticated with at least one configured subscription quota pool (`omp usage`, `omp models <provider> --json`)
- **`agy`** (Antigravity CLI) for Opus fallback; confirm Ultra 5X account, Claude entitlement and no paid overages.

## Local Installation (Symlink Sync)

Keep `~/.gemini/config/skills/engineering-quality`, `~/.gemini/config/skills/workflow-routing`, `~/.gemini/config/skills/review-routing`, and `~/.gemini/config/agents` as real directories (so directory-scanning loaders do not skip symlinked directories). Symlink the skills and custom agents before linking `GEMINI.md`:

```bash
REPO_DIR="$(pwd)"

mkdir -p "$HOME/.gemini/config/skills/engineering-quality" "$HOME/.gemini/config/skills/workflow-routing" "$HOME/.gemini/config/skills/review-routing" "$HOME/.gemini/config/agents"
ln -sfn "$REPO_DIR/skills/engineering-quality/SKILL.md" "$HOME/.gemini/config/skills/engineering-quality/SKILL.md"
ln -sfn "$REPO_DIR/skills/workflow-routing/SKILL.md" "$HOME/.gemini/config/skills/workflow-routing/SKILL.md"
ln -sfn "$REPO_DIR/skills/review-routing/SKILL.md" "$HOME/.gemini/config/skills/review-routing/SKILL.md"
ln -sfn "$REPO_DIR/skills/review-routing/review-models.yaml" "$HOME/.gemini/config/skills/review-routing/review-models.yaml"
ln -sfn "$REPO_DIR/agents/ro-reviewer.md" "$HOME/.gemini/config/agents/ro-reviewer.md"
ln -sfn "$REPO_DIR/GEMINI.md" "$HOME/.gemini/config/GEMINI.md"
```

## Maintenance Workflow

- Develop changes on dedicated branches (never commit directly to `main`) and merge via Pull Requests.
- Run applicable runtime preflight when modifying `review-models.yaml` (`omp --version`, `omp usage`, `omp models <provider> --json`; `agy --version`, `agy models`, `agy agents`).
- Never commit API keys, OAuth tokens, raw reviewer event captures, or local environment reports.
