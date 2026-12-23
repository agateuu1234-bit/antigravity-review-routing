---
name: workflow-routing
description: Select development stages and review gates; manage durable project state, work packages and session recovery for substantial project work.
---

# Workflow Routing V2.3.0

## 1. Scope & Execution Subject

Engineering stages in Sections 1–5 are carried out by delegated Workers and standalone executors (not read-only queries). Pure management and directional decisions by an assigned CEO do NOT repeat engineering workflows or trigger separate review, while CEO delegation, directional sign-off, triage, acceptance, and handoff responsibilities defined here still apply; substantive artifact authorship by any role triggers required review and author-family counting. Section 6 also applies to substantial multi-step, cross-session, or phased work without imposing software stages on pure research. Select the minimum sufficient workflow; `workflow-routing` selects stages/overrides while Superpowers governs execution within those stages. Never reinstate skipped optional stages solely from native defaults, never fabricate artifacts or approvals, and do not edit native skills.

## 2. Classification

Assess clarity, complexity, impact, risk, reversibility, and verifiability before coding (not task title or diff size alone):
- **W3 — Full:** major architecture/cross-system redesign, material design uncertainty, or high-impact/hard-to-reverse changes requiring systematic design and verification.
- **W1 — Fast:** clear requirements/acceptance, localized low-risk easily reversible change, no stricter requirement for added stages.
- **W2 — Standard:** otherwise, including bounded higher-risk fixes not requiring W3 design.

Classify isolated feasibility checks and technical-route experiments by the experiment's own scope, risk, reversibility, and empirical goal (typically W1 or W2 to obtain real, reproducible data first)—not by the downstream product it informs; this never auto-downgrades an already opened gate's tier, weakens real security/data-consistency/acceptance controls, or lets unverified experimental artifacts ship directly as production features. State level, brief reason, and required gates in the existing task context.

## 3. Required Stages & Brainstorming Split

| Stage | W1 | W2 | W3 |
| --- | --- | --- | --- |
| `brainstorming` | OPTIONAL | OPTIONAL | MUST |
| Formal design spec | OPTIONAL | OPTIONAL | MUST |
| `writing-plans` / formal plan | OPTIONAL | MUST | MUST |
| Implementation | MUST | MUST | MUST |
| `verification-before-completion` | MUST | MUST | MUST |
| Independent Product Experience Review (applicable UI changes only) | MUST (UI) | MUST (UI) | MUST (UI) |
| Independent Pre-PR Review | MUST | MUST | MUST |

- **Gate invariants:** Apply Spec Review (before planning) for every formal spec, Plan Review (before coding) for every formal plan, and whole-branch Pre-PR Review before opening any PR (pending if no PR). Never relabel substantive artifacts to evade review. Revisions that could invalidate prior review conclusions require re-verification and independent re-review; unaffected valid evidence and artifacts may be reused, and a single independent whole-branch review satisfies both Superpowers Final Review and Pre-PR Review when reviewed revision, full-branch scope, independence, coverage, verification, and timing all match (UI visual review remains separate). Cite confirmed requirements directly when no spec is required.
- **Product vs. Technical Brainstorming (no second Skill):** Product requirements brainstorming belongs to Owner + Coordinator (skip formal repetition once clear). Technical design brainstorming runs in the engineering workflow; Coordinator directional sign-off (or standalone executor within standing authority) replaces default Superpowers user technical-design confirmation. Contact the owner only on `GEMINI.md` Owner Reserved triggers.
- **Product Experience Review (UI):** REQUIRED at all W levels for software changes affecting user-facing UI appearance or interaction (excluding content/video production); after functional verification and before Pre-PR/completion, exercise the running product and run independent visual review via `review-routing`.
- **Progressive Elaboration:** Specs define requirements, acceptance, constraints, contracts, invariants, and risks at minimum sufficient depth (Spec Review focuses on requirements, key constraints, core contracts, necessary invariants, and design feasibility); plans define executable tasks, dependencies, interfaces, coverage, and verification (Plan Review focuses on implementability, dependencies, task arrangement, and verification coverage); implementation supplies code and tests (Pre-PR Review focuses on actual implementation, real verification/test results, and delivery quality; UI visual review keeps existing independent visual acceptance). Prohibit repeated blocking on `Minor`, `Suggestion`, non-essential design preferences, or later-stage details that can safely wait, and NEVER downgrade or defer genuine current-stage `Critical`/`Major` blockers. These boundaries override conflicting native defaults, never required approvals, TDD, verification, or reviews.

## 4. Delegation, Paths & Worker Delivery Loop

Delegate complete work packages per `GEMINI.md`, providing minimum sufficient tools within existing permissions (no unnecessary credentials or GitHub admin). Rely on Orca native event notifications (`worker_done`, `question`, `escalation`) or bounded waits when synchronously needed—avoid polling (`check`/`status`/`sleep`) and re-running checks Workers already verified with sufficient evidence; approval and progress updates are nonterminal. Inspect other in-flight dispatches only during active coordination, ambiguous state, or anomaly recovery (not mechanically on every receipt). Distinguish startup readiness timeouts, bounded wait timeouts (`ask`/`check --wait`), and task execution itself; native notifications and waits do not guarantee automatic recovery from silent stalls.

**Parallel Dispatch of Independent Work Packages:** Coordinators SHOULD prioritize parallel dispatch of independent packages within existing resource, execution-pool (`resource-routing`), quota, budget, security, and quality limits; serialize only for real dependencies, overlapping writes, resource limits, or net negative coordination cost. Continue advancing unaffected independent packages while a task awaits review, CI, external response, reviewer quota recovery, or a local blocker. Reuse existing Orca orchestration and workspace/branch isolation (or Path A within the primary pool) without adding new schedulers or reporting flows.

- **Path A (Within pool):** Primary-pool Coordinators use native subagents or `run_workflow`; Workers and standalone executors execute directly (commit or hand off patches before ephemeral `share` workspaces close).
- **Path B (Orca):** Required for reserved-pool Coordinators delegating execution. Choose Worker, model, effort, isolation, and dependencies explicitly; reuse suitable Workers.
- **Orca Authorization-Wait Compatibility (Path B):** Normal Worker execution, progress updates, and `worker_done` stay on native Orca event waits without extra approvals or synchronous waits. Only when a Worker genuinely needs a Coordinator decision or authorization (e.g., `R4+` review budget, disputes, or scope/blocker rulings), prefer Orca's locally verified bounded blocking wait (`orca orchestration ask --wait --timeout-ms 900000`, or non-blocking `ask` followed by `orca orchestration check --wait --timeout-ms 900000` / `ask --resume <id> --wait`) rather than relying on async PTY wake alone. Unanswered requests, wait timeouts, Coordinator pauses, or `told: unanswered` status notices NEVER constitute authorization—preserve original authorization boundaries and never self-approve. Only after confirming normal communication cannot recover may the Coordinator stop the stuck Worker and dispatch a replacement on the same Task/branch while preserving task lineage, committed work, standing authorization, and cumulative §5 review ledgers/budgets (never resetting counts). Do not add message middleware, polling scripts, hooks, or daemons.
- **Path C (Optional watching):** Verified Orca Automations only (`watch-pr` requires a bot GitHub connector).

Workers autonomously execute delegated W-level stages per `GEMINI.md` and `review-routing` §3 (including local design, implementation, applicable Superpowers practices, `engineering-quality` checks, verification, UI capture/visual review, routine independent review/rework within allocated budget, and evidence/ledger prep), returning concise verifiable outcomes, exact revisions/digests, ledger references, evidence locations, risks, and blockers while retaining detailed logs locally. Coordinator sets the minimum review tier on dispatch, checks the §5 ledger at acceptance, and organizes independent review for multi-Worker integrated deliverables (never self-issuing `PASS`). Escalate only cross-task conflicts, global choices, missing authority, or hard blockers. Independent Reviewers MUST NOT delegate.

## 5. Reassessment & Recovery

Upgrade W level directly when risk or scope grows; downgrade provisional levels only before substantive design/implementation with evidence. Never split or relabel tasks to evade gates, blockers, or budgets. Reassess technical strategy at any stage via `review-routing` §4 while preserving cumulative records and budgets. Within unchanged approved scope, acceptance, security boundaries, and budget, a Coordinator MAY autonomously dispose of local or gate-level `BLOCKED` states per `review-routing` §4—including advancing unaffected work in parallel (§4), running proportionate isolated experiments (§2), or retiring a genuinely obsolete approach and reorganizing remaining work into genuinely independent delivery units with standalone acceptance value, recorded lineage, carried-forward obligations, and fresh required reviews (each under the unified `8`-round hard cap). Active necessary gates MUST NOT be bypassed, substituted, or reset by technical replacement, renaming, re-dispatching, switching Worker/model/session/branch/workspace, or artificial splitting. Contact the owner ONLY on genuine `GEMINI.md` Owner Reserved changes or when no compliant technical path remains (never proposing extra review rounds as a default fix). Do not add orchestration hooks, state machines, or duplicate tracking systems.

## 6. Durable State & Compaction Recovery

For W3 and other substantial multi-step, cross-session, or phased work, reuse existing non-sensitive Git records (`PROJECT_STATUS`, `DECISION_LOG`, `ROADMAP`, Specs/Plans) and controlled local storage for private/large artifacts. Simple self-contained tasks need no separate state files.

Persist and update **before long-running, irreversible, or costly actions, or relying on changes or dispatching** (chat history and summaries are not authority; preserve exact wording for requirements/authorizations; never infer expanded authority from ambiguity; exclude secrets):
- Effective original requirements, authorizations, prohibitions, and scope/acceptance provenance;
- Assigned role and assignment source, active governance version/baseline, work-package scope/dependencies/status;
- Active Worker assignments (handle, package, workspace/branch, write ownership);
- Material technical decisions/rationale, cumulative substantive author families and review ledger (`rounds used/limit`, `current-round attempted pools`, `temp-recovery`/`invalid-retry` status, historical legacy allowance and exact effective ceiling/remaining balance if any, `invocation balance` derived from the authorized ceiling, approach/re-evaluation rounds, `BLOCKED`/retired state & lineage if reorganized), resource usage/remaining limits, blockers, and next actionable step.

**Start, compaction, handoff, and continuity:** Reconcile actual workspace, Git branch/commit, and PR state before starting or resuming; after compaction or uncertain continuity, reload this full record before deciding or dispatching. Mark unfinished work `IN_PROGRESS`/`BLOCKED` with pending gates and dirty WIP recorded (never force commits/merges). Advance continuously across explicitly authorized packages within standing limits (including authorized business PR merges per `GEMINI.md` once delivery gates and GitHub server-side protections pass) until reaching an owner milestone, designated manual/owner-reserved gate, or authorization boundary. Reassess session fit naturally at package boundaries and hand off at a safe boundary if context threatens continuity—without fixed compaction thresholds, mandatory per-package session switches, or unofficial hooks.