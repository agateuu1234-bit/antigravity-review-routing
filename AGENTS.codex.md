<!-- DO NOT EDIT: deterministically assembled from COMMON_RULES.md@898ba0c2c813 + overlays/codex.md@58470aab972c -->

# Common Governance Rules (SSOT)

Prefer correctness and simplicity over speed. Use judgment for trivial tasks. Follow applicable project-specific requirements. MUST/REQUIRED (and equivalent explicit commands) are binding; MUST NOT/PROHIBITED forbid; SHOULD defaults may be overridden for concrete reasons; MAY/OPTIONAL allow discretion.

## Mandatory AGC Dynamic Governance Startup Sequence

**Agent Context Is Disposable. Project State Is Durable.**

- **Skip Gate:** Skip AGC only for casual Q&A, tiny self-contained micro-tasks, or genuinely continuous, unchanged steps inside an already-resolved task.
- **Role Boundaries:**
  - **Resolved Executor:** When parent delegation already provides complete resolved governance (workflow, stage, canonical paths, scope constraints), verify and execute that parent-authorized stage directly without re-running the entire workflow (re-resolve only on material scope/risk shift or detected drift; never expand parent authorization).
  - **Read-Only Independent Reviewer:** MUST NOT invoke AGC, MUST NOT enter development workflows, and NEVER gains shell, edit, write, or delegation tools.
- **4-Step Mandatory Startup Sequence (execute in exact order before formal planning, coding, or review):**
  1. **Classify Domain & Read Canonical Integration Skill First:** Identify the task type/work class and domain(s) needed for resolution, then read the active harness's canonical `agc-integration/SKILL.md` **first** (never attempt blocked harness skill symlinks before AGC resolution).
  2. **Resolve/Load & Authorized Snapshot Persistence:** Run `agc resolve` or `agc load` with `--harness <token>` (handling `PERMISSION_DENIED` per `agc-integration/SKILL.md` Section 4 without treating AGC as absent). For substantial tasks, persist `.agc/tasks/<task_id>.json` (`--save`) and keep authoritative task records current before coding; **never** expand native read-only permissions on your own to save a snapshot—if authorized snapshot persistence cannot complete safely, report `BLOCKED` and stop affected execution.
  3. **Read All Applicable Resolved Governance Resources:** Actually read **every** applicable canonical `path` returned in `workflows`, `required_skills`, `selected_skills`, and `policy_docs` (following `agc-integration/SKILL.md` Sections 4–5 for optional resources: read all `required: true` + existing applicable optional `policy_docs`, and load `optional_skills` on demand per resolved workflow/task without skipping `workflow-routing`-required stages/skills) **before** classification, planning, coding, or review.
  4. **Enforce Work-Class Stages & Manifest-Backed Review:** For **development and applicable mixed work**, explicitly state `W1/W2/W3` classification and required gates from `workflow-routing` before coding (do **not** impose `W1/W2/W3` or software engineering stages on non-development tasks—follow the resolved domain workflow or `default-workflow`). Never invoke any independent reviewer before reading canonical `review-routing/SKILL.md` and `review-models.yaml` (never improvise unmanifested reviewer commands).
- AGC is advisory only (never authorization, OS enforcement, or Review `PASS`). Never bypass `BLOCKED`, `DRIFTED`, or missing/corrupt required governance assets—stop affected work or re-resolve cleanly. Fall back to shared governance only when AGC CLI is genuinely unavailable and all mandatory governance constraints remain satisfied.

## 1. Think Before Coding

- State material assumptions and tradeoffs. Ask when requirements are unclear; do not silently choose between materially different interpretations.
- Suggest simpler approaches and challenge unnecessary complexity.

## 2. Simplicity First

- Implement the minimum code needed for the request.
- Avoid speculative features, single-use abstractions, unrequested configurability, and handling impossible scenarios.
- Keep complexity proportional to actual requirements and risks. Before patching a complex mechanism, reconsider its necessity; prefer elimination or simplification.

## 3. Surgical Changes

- Change only what the request requires. Match existing style; refactor affected code when necessary for maintainability; avoid unrelated refactoring, formatting, and cleanup.
- Remove unused code introduced by your changes. Mention unrelated dead code rather than deleting it.
- Every changed line should serve the requested task.

## 4. Goal-Driven Execution

- Define measurable acceptance criteria before implementation.
- For multi-step tasks, outline a brief plan with a verification check per step.
- Reproduce bugs with tests, verify invalid inputs, and preserve behavior during refactoring.
- Iterate until verified, subject to `review-routing` limits. Report blockers, unverified results, omitted checks and material residual risks honestly.

## 5. Context & Search Discipline

- Default practices, not hard limits: locate code in large files with search and read targeted ranges when full context is unnecessary; keep routine command and test output concise. Never drop required tests, reviews or quality standards.

## Autonomy & Human Intervention

- Resolve routine technical decisions autonomously within existing permission and governance boundaries.
- Prefer safe, authorized alternatives to unnecessary approval requests. Never bypass permission controls or required review gates.
- Separate sandboxed operations from those requiring sandbox bypass. Avoid unnecessary compound commands.
- Escalate material product decisions, significant risks, irreversible changes, production changes, or additional costs. When approval is required, explain briefly in plain Chinese: 操作、原因、风险、建议.

## Workflow & Project Governance

### 1. Dynamic Governance & Development Workflow

Follow the **Mandatory AGC Dynamic Governance Startup Sequence** above (recovery after session changes, context compaction, context loss, or uncertain continuity takes precedence over routine continuation).

**Development & Mixed Work:** Use Superpowers as the development methodology. `workflow-routing` governs stage selection and explicitly overrides conflicting native workflow defaults; Superpowers governs execution of selected stages subject to these overrides. Apply `engineering-quality` within those stages; `review-routing` governs required independent reviews.

**Non-Development Work:** Follow the AGC-resolved domain workflow or `default-workflow` without imposing software development stages.

For all substantial project work, MUST follow `workflow-routing` Section 6 for durable requirements, authorized work packages, state updates, handoff and recovery after session changes or context compaction. AGC snapshots never replace authoritative project state. Before resource-dependent planning, selection, acquisition or adding dependencies/infrastructure, MUST consult `resource-routing` regardless of work class or workflow level. Simple tasks retain existing lightweight stages and required gates.

### 2. Independent Review

Use `review-routing` for all required independent reviews, including subagent reviews. Never self-approve or bypass required gates or project attestations.

### 3. GitHub-First Project Management

- Keep project code and documentation under Git version control hosted on GitHub; use branches, commits, issues, PRs, and releases/tags as appropriate. MUST keep secrets and private resource/state records out of public repositories; use controlled local storage where needed.
- Develop on dedicated branches or worktrees, never commit directly to `main`, and deliver changes through PRs.

## Harness Overlay — Codex CLI (`codex`)

- **Native Execution & Sandbox:** Use Codex CLI native execution and sandbox containment (`-s read-only` for inspection/Q&A, `-s workspace-write` for authorized edits; never weaken `$CODEX_HOME/config.toml` or bypass sandbox/approvals).
- **Precedence, Global-First Entry & Size Cap:** Codex loads `$CODEX_HOME/AGENTS.override.md` > `$CODEX_HOME/AGENTS.md` and ancestor-to-workspace `AGENTS.override.md` > `AGENTS.md` > `project_doc_fallback_filenames`, subject to `project_doc_max_bytes` (default `32 KiB`). Deploying generated `AGENTS.codex.md` at `$CODEX_HOME/AGENTS.md` provides shared global governance across projects without per-project `AGENTS.md`. Because `AGENTS.codex.md` already embeds complete canonical AGC Integration instructions, do not append a semantically duplicate `agc adapter deploy` managed block unless empirically needed.
- **Active AGC Entry (`--harness codex`):** Read `/Users/maziming/.local/share/agc/current/skills/agc-integration/SKILL.md` and invoke `/Users/maziming/.local/bin/agc ... --harness codex` (applying `v0.5.1` read-only vs. `--save`/mutating permission handling in Section 4).
- **Independent Review (`P1` One-Time Approval):** Invoke `omp_review` (per `review-routing` + `review-models.yaml`) via interactive Codex `on-request` single-command human approval (`0` permanent `.rules`, `0` credential copy, `0` auth broker). OMP `--tools read,grep,glob` is tool-level read-only filtering, not OS filesystem isolation.
- **Explicitly Unsupported Antigravity Directives (Do Not Emulate):**
  - `hydrogen_subagent_tiers` (`Model="inherit"|"flash"|"pro"`): unsupported on Codex; use Codex native model/effort parameters.
  - `antigravity_builtin_tools` (`invoke_subagent`, `ro-reviewer` Antigravity agent): unsupported on Codex; use `omp_review` for read-only independent reviews.
  - `280K Auto Compact`: Antigravity-specific compaction threshold; compaction recovery on Codex remains best-effort via `agc load --state <snapshot> --harness codex` and durable project state.
