# antigravity-review-routing

Global Antigravity governance rules (`GEMINI.md`) and the OMP-backed independent adversarial review routing skill (`skills/review-routing/`).

## Structure

```text
.
├── GEMINI.md                              # Global behavioral guidelines & mandatory review gates
└── skills/
    └── review-routing/
        ├── SKILL.md                       # Risk-based routing, PASS criteria, escalation & round limits
        └── review-models.yaml             # Coordinator manifest (v1.6.1) for OMP read-only reviews
```

## Overview

- **`GEMINI.md`**: Enforces concise engineering discipline and three mandatory independent adversarial review gates (**Spec**, **Plan**, and **Pre-PR**) plus subagent reviews, delegating reviewer routing and termination rules to `review-routing`.
- **`skills/review-routing/SKILL.md`**: Routes reviews by risk, complexity, and verifiability across **L1 (Lightweight)**, **L2 (Deep)**, and **L3 (Flagship)** tiers; enforces heterogeneous model families, read-only isolation, 3-round shared budgets, and evidence-based resolution.
- **`skills/review-routing/review-models.yaml`**: Configures three subscription quota pools (`opencode_go`, `chatgpt_codex`, `kimi_code`), tier fallback order (**L1/L2:** OpenCode Go → Codex → Kimi; **L3:** Codex → Kimi; exceptional dispute escalation: `codex_astra_max`), OMP CLI flags, and the strict no-retry/no-fallback runtime overlay.

## Prerequisites

- **Antigravity** (CLI / IDE / App)
- **`omp`** (`oh-my-pi` CLI) installed and authenticated with at least one configured subscription quota pool (`omp usage`, `omp models <provider> --json`)

## Local Installation (Symlink Sync)

Keep `~/.gemini/config/skills/review-routing` as a real directory (so directory-scanning skill loaders do not skip a symlinked skill directory), and symlink the three files from your local clone of this repository:

```bash
REPO_DIR="$(pwd)"

mkdir -p "$HOME/.gemini/config/skills/review-routing"
ln -sfn "$REPO_DIR/GEMINI.md" "$HOME/.gemini/config/GEMINI.md"
ln -sfn "$REPO_DIR/skills/review-routing/SKILL.md" "$HOME/.gemini/config/skills/review-routing/SKILL.md"
ln -sfn "$REPO_DIR/skills/review-routing/review-models.yaml" "$HOME/.gemini/config/skills/review-routing/review-models.yaml"
```

## Maintenance Workflow

- Develop changes on dedicated branches (never commit directly to `main`) and merge via Pull Requests.
- Run local OMP preflight (`omp --version`, `omp usage`, `omp models <provider> --json`) whenever modifying `review-models.yaml`.
- Never commit API keys, OAuth tokens, raw OMP JSONL captures, or local environment reports.
