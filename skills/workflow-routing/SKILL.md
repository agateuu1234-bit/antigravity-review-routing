---
name: workflow-routing
description: Select development stages and review gates; manage durable project state, work packages and session recovery for substantial project work.
---

# Workflow Routing V2.1.3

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
- **Progressive Elaboration:** Specs define requirements, acceptance, constraints, contracts, invariants, and risks at minimum sufficient depth; plans define executable tasks, dependencies, interfaces, coverage, and verification; implementation supplies code and tests. These boundaries override conflicting native defaults, never required approvals, TDD, verification, or reviews.

## 4. Delegation, Paths & Worker Delivery Loop

Delegate complete deliverable work packages. Provide Workers the minimum sufficient tools within existing permissions (preserve required build, test, and verification tools; never grant unnecessary credentials or GitHub admin). Prefer event waits (`worker_done`/escalations) without polling; approval and progress updates are nonterminal.

**Parallel Dispatch of Independent Work Packages:** Assigned CEOs / Coordinators SHOULD proactively identify independently executable work packages and prioritize parallel dispatch across eligible Workers within existing resource, execution-pool (`resource-routing`; never bypassing pool rules for speed), quota/concurrency, budget, security, and quality constraints to shorten end-to-end project delivery and improve overall execution efficiency. Serialize only when real dependencies, overlapping write ownership, resource/quota limits, or coordination overhead exceeding benefit apply; avoid pointless parallelism. While a task awaits review, CI, or external response, or hits a local blocker, continue advancing other unaffected independent packages. Task splitting, concurrency level, Worker scheduling, and integration strategy are autonomous Coordinator decisions requiring no owner approval. Reuse existing Orca orchestration and workspace/branch isolation (or Path A isolation within the primary pool) without adding new schedulers or reporting flows; all existing W-level workflows, independent review gates, §5 anti-evasion limits, and `GEMINI.md` authority boundaries remain unchanged.

- **Path A (Within pool):** Primary-pool Coordinators use native subagents or `run_workflow`; Workers and standalone executors execute directly (commit or hand off patches before ephemeral `share` workspaces close).
- **Path B (Orca):** Required for reserved-pool Coordinators delegating execution. Choose Worker, model, effort, isolation, and dependencies explicitly; reuse suitable Workers.
- **Orca Authorization-Wait Compatibility (Path B):** Normal Worker execution, progress updates, and `worker_done` stay on native Orca event waits without extra approvals or synchronous waits. Only when a Worker genuinely needs a Coordinator decision or authorization (e.g., `R4+` review budget, disputes, or scope/blocker rulings), prefer Orca's locally verified bounded blocking wait (`orca orchestration ask --wait --timeout-ms 900000`, or non-blocking `ask` followed by `orca orchestration check --wait --timeout-ms 900000` / `ask --resume <id> --wait`) rather than relying on async PTY wake alone. Unanswered requests, wait timeouts, Coordinator pauses, or `told: unanswered` status notices NEVER constitute authorization—preserve original authorization boundaries and never self-approve. Only after confirming normal communication cannot recover may the Coordinator stop the stuck Worker and dispatch a replacement on the same Task/branch while preserving task lineage, committed work, standing authorization, and cumulative §5 review ledgers/budgets (never resetting counts). Do not add message middleware, polling scripts, hooks, or daemons.
- **Path C (Optional watching):** Verified Orca Automations only (`watch-pr` requires a bot GitHub connector).

Workers autonomously execute applicable W-level stages—including local technical design, implementation, `SHOULD` practices (`test-driven-development`, `using-git-worktrees`, `dispatching-parallel-agents`, `systematic-debugging`), `engineering-quality` checks before Pre-PR, verification, UI capture/visual review, routine independent review and rework across authorized rounds within Coordinator-allocated budget (without per-round relaying or extra synchronous CEO approval on normal `PASS`), and eligible native subagents—returning concise outcomes, revisions, review ledger references, evidence locations, risks, and blockers (retaining detailed logs locally). Coordinator sets the minimum review tier on dispatch, verifies the §5 review ledger at delivery acceptance, and organizes independent review for multi-Worker integrated deliverables (clear owner, full coverage; never self-issues `PASS`). Escalate only cross-task conflicts, global choices, missing authority, or hard blockers. Independent Reviewers MUST NOT delegate.

## 5. Reassessment & Recovery

Upgrade W level directly when risk or scope grows; downgrade provisional levels only before substantive design/implementation with evidence. Never split or relabel tasks to evade gates, blockers, or budgets. Reassess technical strategy at any stage via `review-routing` while preserving cumulative records and budgets; only genuinely new owner-approved scope creates new gates. Do not add orchestration hooks, state machines, or duplicate tracking systems.

## 6. Durable State & Compaction Recovery

For W3 and other substantial multi-step, cross-session, or phased work, reuse existing non-sensitive Git records (`PROJECT_STATUS`, `DECISION_LOG`, `ROADMAP`, Specs/Plans) and controlled local storage for private/large artifacts. Simple self-contained tasks need no separate state files.

Persist and update **before long-running, irreversible, or costly actions, or relying on changes or dispatching** (chat history and summaries are not authority; preserve exact wording for requirements/authorizations; never infer expanded authority from ambiguity; exclude secrets):
- Effective original requirements, authorizations, prohibitions, and scope/acceptance provenance;
- Assigned role and assignment source, active governance version/baseline, work-package scope/dependencies/status;
- Active Worker assignments (handle, package, workspace/branch, write ownership);
- Material technical decisions/rationale, cumulative substantive author families and review ledger (`rounds used/limit`, `current-round attempted pools`, `temp-recovery status`, `migration-recovery status`, `invocation balance`, `approach: original|replacement`, switch round(s), remaining recovery balance, `BLOCKED` state), resource usage/remaining limits, blockers, and next actionable step.

**Start, compaction, handoff, and continuity:** Reconcile actual workspace, Git branch/commit, and PR state before starting or resuming; after compaction or uncertain continuity, reload this full record before deciding or dispatching. Mark unfinished work `IN_PROGRESS`/`BLOCKED` with pending gates and dirty WIP recorded (never force commits/merges). Advance continuously across explicitly authorized packages within standing limits (including authorized business PR merges per `GEMINI.md` once delivery gates and GitHub server-side protections pass) until reaching an owner milestone, designated manual/owner-reserved gate, or authorization boundary. Reassess session fit naturally at package boundaries and hand off at a safe boundary if context threatens continuity—without fixed compaction thresholds, mandatory per-package session switches, or unofficial hooks.