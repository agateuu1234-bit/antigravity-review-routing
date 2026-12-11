# GEMINI.md

Prefer correctness and simplicity over speed. Use judgment for trivial tasks. Follow applicable project-specific requirements. MUST/REQUIRED (and equivalent explicit commands) are binding; MUST NOT/PROHIBITED forbid; SHOULD defaults may be overridden for concrete reasons; MAY/OPTIONAL allow discretion.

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

## 5. Resource & Context Discipline (Antigravity)

- Default routine internal development subagents (implementation, tests, internal non-independent spec/quality checks, research) to Hydrogen High: pass `Model="inherit"` when confirmed in the Hydrogen High Executor, otherwise `Model="flash"`. Use `Model="pro"` (Hydrogen XHigh) for complex problems, subtle invariants or when stuck. This does not change `review-routing`.
- Default practices, not hard limits: locate code in large files with search and read targeted ranges when full context is unnecessary; keep routine command and test output concise. Never drop required tests, reviews or quality standards.

## Autonomy & Human Intervention

- Resolve routine technical decisions autonomously within existing permission and governance boundaries.
- Prefer safe, authorized alternatives to unnecessary approval requests. Never bypass permission controls or required review gates.
- Separate sandboxed operations from those requiring sandbox bypass. Avoid unnecessary compound commands.
- Escalate material product decisions, significant risks, irreversible changes, production changes, or additional costs. When approval is required, explain briefly in plain Chinese: 操作、原因、风险、建议.

## Workflow & Project Governance

**Agent Context Is Disposable. Project State Is Durable.**

### 1. Dynamic Governance Routing & Development Workflow

For substantive tasks, domain/risk/scope shifts, or task recovery across sessions/compaction (skip only casual Q&A, tiny self-contained micro-tasks, or genuinely continuous unchanged steps), first read `/Users/maziming/.local/share/agc/current/skills/agc-integration/SKILL.md` and invoke `/Users/maziming/.local/bin/agc --library /Users/maziming/.local/share/agc/library --source-root gov=/Users/maziming/Coding/Prj_Review/skills --source-root superpowers=/Users/maziming/.gemini/config/plugins/superpowers/skills --source-root agents_skills=/Users/maziming/.agents/skills`. When session switch, context compaction (e.g., native summary markers such as `CONTEXT_SUMMARY`), context loss, or uncertain continuity occurs, recovery takes precedence—MUST NOT skip recovery as an unchanged/routine continuation step: prefer `load` on an existing valid snapshot (using its known path or locating it via project records / `.agc/tasks/`), or re-resolve if none exists (never expanding authorization or resetting Review Budget), read required governance resources, and restore authoritative Project State, authorizations, constraints, budgets, and Review records per `workflow-routing` Section 6 before continuing affected substantive work (native compaction detection is best-effort and not guaranteed deterministic across harnesses). Read and follow the canonical `path` of every returned `workflows`, `required_skills`, and `selected_skills` entry before affected execution; treat `optional_skills` as candidates loaded on demand per `workflow-routing`, active stage, and task needs—never mechanically load all candidates or use full candidate reading as a governance quality metric, never skip a skill/stage that `workflow-routing` requires merely because it was listed as optional, and avoid needless re-reads while resources remain valid, undrifted, and continuously in context. AGC `RESOLVED`/`LOADED` outputs are advisory resolution and integrity checks only (`is_authorization_or_pass: false`), never user authorization, OS enforcement, or Review `PASS`.

- **Development & Mixed Work:** AGC selects applicable governance resources; it does not replace the development methodology. Use Superpowers as the development methodology. `workflow-routing` governs stage selection and explicitly overrides conflicting native workflow defaults; Superpowers governs execution of selected stages subject to these overrides. Apply `engineering-quality` within those stages; `review-routing` governs required independent reviews. Execute these in the **same session** without duplicate routing, duplicate planning, or duplicate review.
- **Non-Development Work:** Follow the AGC-resolved domain workflow or `default-workflow` without forcing full `W1/W2/W3` software development stages, while keeping truthfulness, permissions, and applicable independent review intact.
- **Unconditional Resource & Durable State Requirements:** Before resource-dependent planning, selection, acquisition, or adding dependencies/infrastructure, MUST consult `resource-routing` regardless of `work_class` or workflow level. For all substantial project work (development, mixed, or non-development), MUST follow `workflow-routing` Section 6 for applicable durable requirements, authorizations, work packages, Project State updates, handoff, and recovery after session changes or context compaction (without forcing non-development tasks into `W1/W2/W3` software development stages). AGC state snapshots (`.agc/tasks/<task_id>.json`) record advisory governance resolution results only and never replace authoritative project state, user authorization, or Review records. Simple tasks retain existing lightweight stages and required gates.
- **Failure & Fallback Boundaries:** If AGC CLI/environment is unavailable (e.g., missing binary or sandbox restriction), legally fall back to native `workflow-routing`/`Superpowers`/`engineering-quality`/`review-routing` ONLY when native governance satisfies all mandatory constraints for the task. **Never** fall back to bypass an explicit AGC `BLOCKED` (exit `1`), `DRIFTED` (exit `3`), or missing/corrupt required governance asset—stop affected work and report `BLOCKED` or re-resolve cleanly before proceeding.

### 2. Independent Review

Use `review-routing` for all required independent reviews, including subagent reviews. Never self-approve or bypass required gates or project attestations.

### 3. GitHub-First Project Management

- Keep project code and documentation under Git version control hosted on GitHub; use branches, commits, issues, PRs, and releases/tags as appropriate. MUST keep secrets and private resource/state records out of public repositories; use controlled local storage where needed.
- Develop on dedicated branches or worktrees, never commit directly to `main`, and deliver changes through PRs.