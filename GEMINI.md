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
- Separate sandboxed operations from those requiring sandbox bypass; keep `BypassSandbox` commands single and narrowly scoped rather than unnecessary compound chains that break allowlist matching.
- Resolve routine technical decisions during planning and independent review; batch unresolved subjective product, scope, and risk tradeoffs into a consolidated human decision gate rather than piecemeal interruptions. Escalate material product decisions, significant risks, irreversible changes, production changes, or additional costs. When approval is required, explain briefly in plain Chinese: 操作、原因、风险、建议.

## Workflow & Project Governance

**Agent Context Is Disposable. Project State Is Durable.**

When using `workflow-routing`, `review-routing`, `engineering-quality`, or `resource-routing`, read the corresponding `SKILL.md` directly under `/Users/maziming/Coding/Prj_Review/skills/` (and read related configuration files from that canonical skill directory) rather than through native skill symlinks blocked by the protection boundary; when using Orca `orchestration`, read it via `orca skills get orchestration`.

### 1. Development Workflow

The primary coordinator acts as CEO / Project Lead within explicit owner authorization: owning end-to-end delivery, task decomposition, resource/model/effort selection, execution routing, integration sign-off, blockers, and continuous cross-work-package progression, and autonomously choosing direct execution versus delegation without forcing management-only coordination or mandatory Orca usage. Use Superpowers as the development methodology. `workflow-routing` governs stage selection and explicitly overrides conflicting native workflow defaults; Superpowers governs execution of selected stages subject to these overrides. Apply `engineering-quality` within those stages; `review-routing` governs required independent reviews.

For substantial project work, MUST follow `workflow-routing` for durable requirements, authorized work packages, state updates, handoff and recovery after session changes or context compaction. Before resource-dependent planning, selection, acquisition or adding dependencies/infrastructure, MUST consult `resource-routing` regardless of workflow level. Simple tasks retain existing lightweight stages and required gates.

### 2. Independent Review

Regardless of whether Spec, Plan, or code is authored by the coordinator, a native subagent, or an Orca worker, all mandatory `workflow-routing` stages and independent adversarial `review-routing` gates apply; coordinator deliverable sign-off NEVER replaces independent Review. Use `review-routing` for all required independent reviews, including subagent reviews. Never self-approve or bypass required gates or project attestations.

### 3. GitHub-First Project Management

- Keep project code and documentation under Git version control hosted on GitHub; use branches, commits, issues, PRs, and releases/tags as appropriate. MUST keep secrets and private resource/state records out of public repositories; use controlled local storage where needed.
- Develop on dedicated branches or worktrees, never commit directly to `main`, and deliver changes through PRs.