# antigravity-review-routing

Shared Antigravity and Codex governance (`GEMINI.md` and its `AGENTS.md` symlink) and shared routing/quality skills (`skills/workflow-routing/`, `skills/review-routing/`, `skills/engineering-quality/`, `skills/resource-routing/`).

## Structure

```text
.
├── AGENTS.md                              # Native Codex entry → GEMINI.md
├── GEMINI.md                              # Global engineering principles, governance links & GitHub-first rules
├── agents/
│   └── ro-reviewer.md                     # Read-only custom agy reviewer agent (excludeDefaultComponents, read_file-only)
└── skills/
    ├── engineering-quality/
    │   └── SKILL.md                       # Proportionate design, refactoring, test & verification practices
    ├── workflow-routing/
    │   └── SKILL.md                       # Adaptive workflow, durable state & session recovery
    ├── resource-routing/
    │   └── SKILL.md                       # Resource discovery, selection & authorization
    └── review-routing/
        ├── SKILL.md                       # Risk-based routing, PASS criteria, escalation & round limits
        └── review-models.yaml             # Coordinator manifest (v1.8.2) for OMP and agy reviews
```

## Overview

- **`GEMINI.md`**: Enforces concise engineering discipline, sets Superpowers as methodology with `workflow-routing` governing stage selection and overrides, applies `engineering-quality`, routes all required independent reviews through `review-routing`, and preserves GitHub-first rules.
- **`skills/engineering-quality/SKILL.md`**: Applies proportionate KISS/YAGNI/DRY/SOLID design, boundary validation, behavior-focused testing, and complexity/maintainability checks within existing stages without adding new gates.
- **`skills/workflow-routing/SKILL.md`**: Classifies development tasks into **W1 (Fast)**, **W2 (Standard)**, or **W3 (Full)**; defines MUST/OPTIONAL stage gates, `SHOULD` engineering practices, dynamic escalation without budget resets, Superpowers precedence, and durable project state, work packages, handoff and recovery for substantial work.
- **`skills/resource-routing/SKILL.md`**: Requires resource discovery before relevant planning/acquisition, fit-first reuse and authorization. The real resource inventory is private and local, not a repository file.
- **`skills/review-routing/SKILL.md`**: Routes reviews by risk, complexity, and verifiability across **L1 (Lightweight)**, **L2 (Deep)**, and **L3 (Flagship)** tiers; enforces heterogeneous model families, read-only review policy, 3-round soft / 6-round automatic / 8-round maximum per-gate budgets (one user-authorized extension), and evidence-based resolution.
- **`agents/ro-reviewer.md`**: Defines the declarative `agy` read-only custom reviewer (`excludeDefaultComponents: true`, `inheritMcp: false`, `tools: [read_file]`), structurally excluding `run_command`, writes/edits, delegation, and workflows.
- **`skills/review-routing/review-models.yaml`**: Configures four subscription pools and fallback order (**L1/L2:** OpenCode Go → Kimi → Codex, **L3:** Antigravity Opus 5.5 High → Kimi → Codex Sol High; exceptional capability escalation: `codex_astra_max`). OMP retains its strict overlay; `agy` runs `--agent ro-reviewer` in plan/sandbox mode with coordinator-supplied file paths, `read_file`-only `stream-json` auditing, and explicitly documented CLI limitations.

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
ln -sfn "$REPO_DIR/agents/ro-reviewer.md" "$HOME/.gemini/config/agents/ro-reviewer.md"
ln -sfn "$REPO_DIR/GEMINI.md" "$HOME/.gemini/config/GEMINI.md"
```

Before activation, establish or reconcile the owner-approved inventory at `~/.local/share/agent-governance/RESOURCE_INVENTORY.md` (or another controlled local-only path, e.g. directory mode 0700 and file mode 0600). Preserve existing data, keep the inventory outside Git checkouts and cloud sync with owner-only access (e.g. mode 0600), and never commit the populated inventory, private project state or credentials. Update the inventory when subscriptions or entitlements change; an eligible tier change within the approved Antigravity pool does not require a governance release. The inventory does not override the approved reviewer billing policy or authorize new accounts.

### Codex activation and rollback

Only after owner approval, use the reviewed checkout at the canonical path above. Existing Antigravity links go live when that checkout advances. Record its old commit and back up existing entries including empty files and symlinks before changing anything. Check [Codex instruction precedence](https://developers.openai.com/codex/guides/agents-md/) in the actual Codex home and project. A nonempty home `AGENTS.override.md` wins. Stop on an override, custom instructions or a [skill name collision](https://developers.openai.com/codex/skills/) and reconcile with the owner. Move the backed-up empty home entry aside first. From the approved checkout, with all destinations absent:

```bash
home="${CODEX_HOME:-$HOME/.codex}"
mkdir -p "$home" "$HOME/.agents/skills" &&
ln -s "$PWD/AGENTS.md" "$home/AGENTS.md" &&
for name in workflow-routing review-routing engineering-quality resource-routing; do
  ln -s "$PWD/skills/$name" "$HOME/.agents/skills/$name" || break
done
```

Keep native Superpowers and Orca installations. Verify all five link targets, including access to the adjacent review manifest. Start fresh Codex and Antigravity sessions in a clean project, check both role principles before file reads, confirm the four skills and test ordinary execution and dispatched work separately. Existing sessions may retain older instructions.

On failure or rollback, remove only links created here after checking their targets and restore the exact previous entries. Point affected Antigravity and Codex links together at a clean checkout of the recorded previous revision where applicable. Verify fresh sessions against the original baseline. Leave permissions, context limits and unrelated skills intact.

## Maintenance Workflow

- Develop changes on dedicated branches (never commit directly to `main`) and merge via Pull Requests.
- Run applicable runtime preflight when modifying `review-models.yaml` (`omp --version`, `omp usage`, `omp models <provider> --json`; `agy --version`, `agy models`, `agy agents`).
- Never commit API keys, OAuth tokens, raw reviewer event captures, or local environment reports.
