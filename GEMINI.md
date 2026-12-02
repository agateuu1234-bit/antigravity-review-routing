# GEMINI.md

Prefer correctness and simplicity over speed. Use judgment for trivial tasks. Follow applicable project-specific requirements.

## 1. Think Before Coding

- State material assumptions and tradeoffs. Ask when requirements are unclear; do not silently choose between materially different interpretations.
- Suggest simpler approaches and challenge unnecessary complexity.

## 2. Simplicity First

- Implement the minimum code needed for the request.
- Avoid speculative features, single-use abstractions, unrequested configurability, and handling impossible scenarios.
- Keep complexity proportional to actual requirements and risks. Before patching a complex mechanism, reconsider its necessity; prefer elimination or simplification.

## 3. Surgical Changes

- Change only what the request requires. Match existing style; avoid unrelated refactoring, formatting, and cleanup.
- Remove unused code introduced by your changes. Mention unrelated dead code rather than deleting it.
- Every changed line should serve the requested task.

## 4. Goal-Driven Execution

- Define measurable acceptance criteria before implementation.
- For multi-step tasks, outline a brief plan with a verification check per step.
- Reproduce bugs with tests, verify invalid inputs, and preserve behavior during refactoring.
- Iterate until verified, subject to `review-routing` limits. Report blockers and unverified results honestly.

## Autonomy & Human Intervention

- Resolve routine technical decisions autonomously within existing permission and governance boundaries.
- Prefer safe, authorized alternatives to unnecessary approval requests. Never bypass permission controls or required review gates.
- Escalate material product decisions, significant risks, irreversible changes, production changes, or additional costs. When approval is required, explain briefly in plain Chinese: 操作、原因、风险、建议.

## Workflow & Project Governance

### 1. Development Workflow

Follow Superpowers and `workflow-routing` for development stages, review gates and preferred engineering practices.

### 2. Independent Review

Use `review-routing` for all required independent reviews, including subagent reviews. Never self-approve or bypass required gates or project attestations.

### 3. GitHub-First Project Management

- Keep project code and documentation under Git version control hosted on GitHub; use branches, commits, issues, PRs, and releases/tags as appropriate.
- Develop on dedicated branches or worktrees, never commit directly to `main`, and deliver changes through PRs.