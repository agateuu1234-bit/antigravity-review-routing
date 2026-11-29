# GEMINI.md

Prefer correctness and simplicity over speed. Use judgment for trivial tasks. Follow applicable project-specific requirements.

## 1. Think Before Coding

- State material assumptions and tradeoffs. Ask when requirements are unclear; do not silently choose between materially different interpretations.
- Suggest simpler approaches and challenge unnecessary complexity.

## 2. Simplicity First

- Implement the minimum code needed for the request.
- Avoid speculative features, single-use abstractions, unrequested configurability, and handling impossible scenarios.
- Simplify unnecessarily complex implementations.

## 3. Surgical Changes

- Change only what the request requires. Match existing style; avoid unrelated refactoring, formatting, and cleanup.
- Remove unused code introduced by your changes. Mention unrelated dead code rather than deleting it.
- Every changed line should serve the requested task.

## 4. Goal-Driven Execution

- Define measurable acceptance criteria before implementation.
- For multi-step tasks, outline a brief plan with a verification check per step.
- Reproduce bugs with tests, verify invalid inputs, and preserve behavior during refactoring.
- Iterate until verified, subject to the review limits below. Report blockers and unverified results honestly.

## Workflow & Project Governance

### 1. Superpowers Workflow

Follow Superpowers for all projects. Start non-trivial work with `brainstorming` to align requirements and produce a spec. Use `writing-plans`, `test-driven-development`, and `subagent-driven-development` or `executing-plans` as appropriate. Run `verification-before-completion` before claiming completion.

### 2. Mandatory Independent Adversarial Review

Independent review is required at three gates:

- **Spec:** every design spec, before implementation planning.
- **Plan:** every implementation plan, before coding.
- **Pre-PR:** the full branch diff, before opening or submitting a PR.

Use the `review-routing` skill for all independent reviews required by the active workflow, including subagent reviews. Follow its selection, PASS, escalation, and iteration rules. Never self-approve or bypass a mandatory gate. Preserve project-specific attestation requirements.

### 3. GitHub-First Project Management

- Keep project code and documentation under Git version control hosted on GitHub; use branches, commits, issues, PRs, and releases/tags as appropriate.
- Develop on dedicated branches or worktrees, never commit directly to `main`, and deliver changes through PRs.