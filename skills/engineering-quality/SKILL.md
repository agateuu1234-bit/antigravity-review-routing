---
name: engineering-quality
description: Apply proportionate engineering practices to software design, implementation, refactoring, tests, verification and review; prevent complexity and maintainability regressions.
---

# Engineering Quality

Apply within the existing workflow and project requirements. Scale effort to risk and scope; do not add stages, reviews, approvals or routine documents.

## Design and implementation

- **KISS / YAGNI:** choose the simplest design meeting current requirements; prefer existing mechanisms, standard libraries and mature dependencies. Justify new abstractions, states, retries, recovery and concurrency by credible risks and requirements.
- **DRY:** give each business rule one authoritative implementation; tolerate incidental similarity rather than premature abstraction.
- **SOLID / separation of concerns:** prefer single responsibility, cohesive modules, narrow interfaces, substitutable contracts and stable dependency direction; extend where useful, avoid speculative interfaces, cycles and leaky boundaries. Prefer composition when simpler.
- Use clear names, explicit contracts and invariants, shallow control flow and idiomatic code. Validate at boundaries; fail clearly, preserve necessary recovery, resource safety and data integrity.
- Refactor affected code when repeated patches, growing branches or mixed responsibilities make maintenance harder. Preserve behavior and tests; remove obsolete code made redundant by the change. Prefer eliminating states or layers to merely relocating complexity.
- Test observable behavior, credible failure modes and changed invariants. Avoid redundant cases and brittle implementation-coupled tests; retain necessary coverage and security/reliability guarantees.

## Verification and review

- Reuse project-defined commands, tool versions, configs and CI. For substantive code changes, inspect affected complexity, nesting, size, duplication and dependency direction using applicable mature tools (e.g. Ruff C901 for Python, SwiftLint for Swift, ESLint for JS/TS). The main agent runs checks; reviewers evaluate evidence within their existing permissions.
- If useful checks are absent, report the gap and recommend a minimal project-local integration; implement it when in scope. Begin in observation mode for legacy debt unless project policy requires enforcement. Keep tool errors distinct from findings; use consistent versions, configs and scope for comparisons.
- Focus on new and changed code; assess increases in existing hotspots against the base revision when feasible. As screening heuristics, flag function cyclomatic complexity above 10 (especially above 20), deep nesting, excessive function/file size and tight coupling; use language/project-specific thresholds. Metrics are signals, not universal gates.
- Do not game metrics, suppress findings, skip tests, weaken rules or reset baselines to obtain PASS. Do not force unrelated cleanup or remove required safeguards. For material regressions, simplify or refactor within scope, or explain the justified tradeoff and follow existing review/CI requirements. Report unavailable checks and unresolved risks honestly.
