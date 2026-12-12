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

### 1. Dynamic Governance & Development Workflow

**AGC routing:** For substantive tasks, material domain/risk/scope/role changes, or recovery, MUST read and follow `/Users/maziming/.local/share/agc/current/skills/agc-integration/SKILL.md`. Recovery after session changes, context compaction, context loss or uncertain continuity takes precedence over routine continuation. AGC is advisory, never authorization, OS enforcement or Review `PASS`. If AGC is unavailable, fall back only when all mandatory governance remains satisfied; never bypass `BLOCKED`, `DRIFTED` or missing/corrupt required governance assets—stop affected work or re-resolve cleanly.

**Development & Mixed Work:** Use Superpowers as the development methodology. `workflow-routing` governs stage selection and explicitly overrides conflicting native workflow defaults; Superpowers governs execution of selected stages subject to these overrides. Apply `engineering-quality` within those stages; `review-routing` governs required independent reviews.

**Non-Development Work:** Follow the AGC-resolved domain workflow or `default-workflow` without imposing software development stages.

For all substantial project work, MUST follow `workflow-routing` Section 6 for durable requirements, authorized work packages, state updates, handoff and recovery after session changes or context compaction. AGC snapshots never replace authoritative project state. Before resource-dependent planning, selection, acquisition or adding dependencies/infrastructure, MUST consult `resource-routing` regardless of work class or workflow level. Simple tasks retain existing lightweight stages and required gates.

### 2. Independent Review

Use `review-routing` for all required independent reviews, including subagent reviews. Never self-approve or bypass required gates or project attestations.

### 3. GitHub-First Project Management

- Keep project code and documentation under Git version control hosted on GitHub; use branches, commits, issues, PRs, and releases/tags as appropriate. MUST keep secrets and private resource/state records out of public repositories; use controlled local storage where needed.
- Develop on dedicated branches or worktrees, never commit directly to `main`, and deliver changes through PRs.