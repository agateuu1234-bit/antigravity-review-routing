---
name: workflow-routing
description: Select development stages and review gates when starting or resuming development or when scope or risk changes.
---

# Workflow Routing V1.0.0

## 1. Scope

Apply to development changes, not read-only queries. Select the minimum sufficient workflow. Respect user instructions, stricter project requirements, permissions and genuine technical prerequisites. Under GEMINI.md, this skill selects stages and preferred practices; native Superpowers governs their execution except for explicit routing overrides. A skipped optional stage is not reinstated solely by a native hard gate, mandatory default prerequisite or next-skill transition. Reuse established requirements and design decisions; if a genuine prerequisite is missing, resolve it before proceeding. Never fabricate artifacts or approvals or waive material user decisions. Resolve or report remaining conflicts; do not edit native skills.

## 2. Classification

Inspect relevant requirements and code before implementation. Assess clarity, complexity, impact, risk, reversibility and verification; do not classify by task name or diff size alone.

- **W3 — Full**, if any apply: major system/architecture or cross-system redesign; material uncertainty requiring design resolution; high-impact, complex or hard-to-reverse changes requiring systematic design and verification.
- **W1 — Fast**, only if all apply: clear requirements and acceptance criteria; straightforward localized change; low risk, easily reversible and verifiable; no stricter requirement for additional stages.
- **W2 — Standard** otherwise, including bounded high-risk fixes not requiring W3 design.

Briefly state the level, reason and required gates in the existing task context. No separate record or routing approval required.

## 3. Required Stages (in order)

| Stage | W1 | W2 | W3 |
| --- | --- | --- | --- |
| `brainstorming` | OPTIONAL | OPTIONAL | MUST |
| Formal design spec | OPTIONAL | OPTIONAL | MUST |
| `writing-plans` / formal implementation plan | OPTIONAL | MUST | MUST |
| Implementation | MUST | MUST | MUST |
| `verification-before-completion` | MUST | MUST | MUST |
| Independent Pre-PR Review | MUST | MUST | MUST |

MUST = required; OPTIONAL = coordinator decides. If brainstorming is selected, follow its design and approval requirements and associated spec/plan steps unless explicitly and validly omitted by this routing; never omit a required stage or material approval. Apply these independent gates at every level:
- Spec Review for every formal spec before implementation planning.
- Plan Review for every formal plan before coding.
- Pre-PR Review of the full branch diff before opening/submitting any PR. If no PR is being opened, this gate remains pending, not waived.

Re-review materially revised artifacts. Brief acceptance checklists, investigation notes and informal W1 outlines are not formal specs/plans; never relabel substantive artifacts to evade review. Preserve other required reviews, user decisions, approvals, acceptance criteria and CI. Never claim unperformed verification. When no formal spec is required or produced, writing-plans may cite confirmed user requirements or an accessible requirements record as its source of truth, including for its Spec reference and Global Constraints; do not create a formal spec solely to satisfy the native plan template, and preserve applicable human approvals.

## 4. Preferred Engineering Practices (SHOULD, all levels)

Default to the following when applicable; this explicit SHOULD policy overrides stricter native defaults for selecting these practices, including TDD and delegation. Deviate for concrete task constraints, unavailable capabilities or disproportionate overhead, not convenience or W level. Preserve required behavioral verification and project rules. No routine exception log required.

- `test-driven-development`: behavioral changes and bugs; prefer failing tests first, not artificial tests for cosmetic changes.
- `using-git-worktrees`: dedicated worktree per independent task; reuse suitable existing isolation and preserve other work.
- `subagent-driven-development` / `executing-plans`: choose by task shape. Delegate meaningful bounded, independent tasks with acceptance criteria to subagents; prefer inline `executing-plans` for tightly coupled small slices that share large files, to avoid repeated context reloads. Both keep TDD, the ledger and required reviews; integrate and verify results using available tools.
- `dispatching-parallel-agents`: parallelize independent tasks safely; avoid overlapping writes and respect dependencies.
- `systematic-debugging`: reproduce failures and address root causes, not speculative fixes.

Apply `engineering-quality` during design and implementation as relevant. For material code changes, complete its applicable quality verification during the required verification stage before Pre-PR Review; supply findings, regression assessment and justified omissions to the reviewer. No additional gate or routine artifact is required.

Choose other skills as needed; follow native requirements subject to the explicit overrides above. Do not fabricate tool use, use read-only OMP reviewers as implementers, or compromise reviewer independence or permissions.

## 5. Reassessment and Review

Reassess on material changes. Upgrade directly as needed; complete newly required stages and gates before affected implementation, reusing valid work. Reduce provisional levels only before substantive design or implementation, based on evidence; never downgrade or split tasks to evade gates, blockers or budgets.

When fixes fail to converge, reassess root cause, necessity, scope and strategy before continuing. Obtain user decisions on material scope changes or unresolved requirements. A genuinely new, explicitly approved scope may have new gates; preserve prior records and budgets.

W levels select stages; L tiers select reviewers independently. Follow `review-routing` for all required reviews, including applicable subagent reviews, budgets, escalation, PASS, BLOCKED and record retention. For required independent review gates, review-routing takes precedence over native Superpowers self-review fallbacks, no-re-review instructions and parked-blocker exits; a single independent whole-branch review may satisfy both Superpowers Final Review and Pre-PR Review when scope, reviewed revision, coverage, independence and verification match. Reuse equivalent verification evidence for the same revision and scope; rerun affected checks after material changes. Do not add reviews solely because of W level or reset existing budgets. Do not add hooks, ledgers or state machines.
