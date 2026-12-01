# antigravity-review-routing

Global Antigravity governance rules (`GEMINI.md`) and shared routing skills (`skills/workflow-routing/`, `skills/review-routing/`).

## Structure

```text
.
├── GEMINI.md                              # Global engineering principles, governance links & GitHub-first rules
└── skills/
    ├── workflow-routing/
    │   └── SKILL.md                       # Adaptive workflow routing (W1/W2/W3 stages, gates & practices)
    └── review-routing/
        ├── SKILL.md                       # Risk-based routing, PASS criteria, escalation & round limits
        └── review-models.yaml             # Coordinator manifest (v1.7.0) for OMP read-only reviews
```

## Overview

- **`GEMINI.md`**: Enforces concise engineering discipline, delegates stage/gate selection to Superpowers + `workflow-routing`, routes all required independent reviews through `review-routing`, and preserves GitHub-first rules.
- **`skills/workflow-routing/SKILL.md`**: Classifies development tasks into **W1 (Fast)**, **W2 (Standard)**, or **W3 (Full)**; defines MUST/OPTIONAL stage gates, `SHOULD` engineering practices, dynamic escalation without budget resets, and Superpowers precedence.
- **`skills/review-routing/SKILL.md`**: Routes reviews by risk, complexity, and verifiability across **L1 (Lightweight)**, **L2 (Deep)**, and **L3 (Flagship)** tiers; enforces heterogeneous model families, read-only isolation, 3-round soft / 6-round hard shared budgets, and evidence-based resolution.
- **`skills/review-routing/review-models.yaml`**: Configures three subscription quota pools (`opencode_go`, `chatgpt_codex`, `kimi_code`), tier fallback order (**L1/L2:** OpenCode Go → Codex → Kimi; **L3:** Codex → Kimi; exceptional escalation for unresolved material disputes or persistent stagnation: `codex_astra_max`), OMP CLI flags, and the strict no-retry/no-fallback runtime overlay.

## Prerequisites

- **Antigravity** (CLI / IDE / App)
- **`omp`** (`oh-my-pi` CLI) installed and authenticated with at least one configured subscription quota pool (`omp usage`, `omp models <provider> --json`)

## Local Installation (Symlink Sync)

Keep `~/.gemini/config/skills/workflow-routing` and `~/.gemini/config/skills/review-routing` as real directories (so directory-scanning skill loaders do not skip symlinked skill directories). Symlink the skills before linking `GEMINI.md`:

```bash
REPO_DIR="$(pwd)"

mkdir -p "$HOME/.gemini/config/skills/workflow-routing" "$HOME/.gemini/config/skills/review-routing"
ln -sfn "$REPO_DIR/skills/workflow-routing/SKILL.md" "$HOME/.gemini/config/skills/workflow-routing/SKILL.md"
ln -sfn "$REPO_DIR/skills/review-routing/SKILL.md" "$HOME/.gemini/config/skills/review-routing/SKILL.md"
ln -sfn "$REPO_DIR/skills/review-routing/review-models.yaml" "$HOME/.gemini/config/skills/review-routing/review-models.yaml"
ln -sfn "$REPO_DIR/GEMINI.md" "$HOME/.gemini/config/GEMINI.md"
```

## Maintenance Workflow

- Develop changes on dedicated branches (never commit directly to `main`) and merge via Pull Requests.
- Run local OMP preflight (`omp --version`, `omp usage`, `omp models <provider> --json`) whenever modifying `review-models.yaml`.
- Never commit API keys, OAuth tokens, raw OMP JSONL captures, or local environment reports.
