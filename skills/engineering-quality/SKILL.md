---
name: engineering-quality
description: Apply proportionate engineering practices to software design, implementation, refactoring, tests, verification and review; prevent complexity and maintainability regressions.
---

# Engineering Quality

Apply within the existing workflow and project requirements. Scale effort to risk and scope; do not add stages, reviews, approvals or routine documents.

## Design and implementation

- **KISS / YAGNI:** choose the simplest design meeting current requirements; prefer existing mechanisms, then standard library/platform features, installed dependencies and minimal new code; avoid new dependencies for trivial code. Justify new abstractions, states, retries, recovery and concurrency by credible risks and requirements. When worthwhile, consider bounded, isolated trials. Let measurements guide iteration. Keep only verified gains within quality constraints and stop when further gains no longer justify costs. If uncertain or stalled, consider comparing independent approaches against common criteria.
- **DRY:** give each business rule one authoritative implementation; tolerate incidental similarity rather than premature abstraction.
- **SOLID / separation of concerns:** prefer single responsibility, cohesive modules, narrow interfaces, substitutable contracts and stable dependency direction; extend where useful, avoid speculative interfaces, cycles and leaky boundaries. Prefer composition when simpler.
- Use clear names, explicit contracts and invariants, shallow control flow and idiomatic code. Validate at boundaries; fail clearly, preserve necessary recovery, resource safety and data integrity.
- Refactor affected code when repeated patches, growing branches or mixed responsibilities make maintenance harder. Trace relevant callers, tests, fixtures, configs and exports before changing shared behavior. Preserve behavior, tests, validation and error handling; split by responsibility, not metrics; remove obsolete code made redundant by the change. Prefer eliminating states or layers to merely relocating complexity.
- Test observable behavior, credible failure modes and changed invariants. Avoid redundant cases and brittle implementation-coupled tests; retain necessary coverage and security/reliability guarantees. For coverage gaps, consider trusted references, differential or property tests, or targeted mutations. For optimization trials, check baseline repeatability and validate evaluator assumptions against the contract. Use independent test cases when overfitting threatens validity.

## Verification and review

- For material code changes, complete applicable quality verification before independent Pre-PR Review. Reuse project commands, pinned tools and CI. Check compatibility and safety before reusing project assets. Preserve proven tools and methods within the project when expected savings justify upkeep. If suitable checks are absent, autonomously select, install and configure minimal mature stack-appropriate tools within scope and permissions. For new projects, establish minimal applicable checks; for legacy debt, start in observation mode unless project rules require enforcement. Report unavailable checks; avoid unnecessary toolchains.
- Run applicable checks and assess new or worsening findings in changed code and affected dependencies against the relevant base revision using consistent tools, rules and scope (assess new code directly when no base exists). Cover applicable complexity, nesting, structural size, duplication, dead code, code smells, cohesion, coupling and maintainability. Use targeted inspection where metrics cannot assess design; explain unavailable comparisons or inapplicable checks briefly.
- Assess actual results, not exit status or green observation-only CI. Distinguish findings from execution failures and unrelated legacy debt. Cyclomatic complexity above 10 (especially above 20), deep nesting and oversized modules are screening signals; use project/language-specific rules, not universal gates. Scale depth to risk; trivial changes need no irrelevant analysis.
- Resolve material regressions within scope or document justified tradeoffs under existing review and CI rules. Never game metrics, weaken tests or rules, suppress findings, reset baselines, or remove necessary safeguards to obtain PASS.
- Record concise evidence in existing verification results or the PR: base/head, scope, checks, relevant new/worsening findings and dispositions, or reasons for omissions. The executor runs verification tools. Reviewers assess the evidence with existing permissions. No additional gate or routine report.
