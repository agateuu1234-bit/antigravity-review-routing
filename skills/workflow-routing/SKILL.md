---
name: workflow-routing
description: Select development stages and review gates; manage durable project state, work packages and session recovery for substantial project work.
---

# Workflow Routing V1.1.2

## 1. Scope

Sections 1–5 govern software-development changes, not simple read-only queries or operation of an existing product or workflow. Section 6 also applies to substantial research and other ongoing project work without imposing software-development stages on those tasks. Select the minimum sufficient workflow. Respect user instructions, stricter project requirements, permissions and genuine technical prerequisites. Under the shared governance entry, this skill selects stages and preferred practices; native Superpowers governs their execution except for explicit routing overrides. A skipped optional stage is not reinstated solely by a native hard gate, mandatory default prerequisite or next-skill transition. Reuse established requirements and design decisions; if a genuine prerequisite is missing, resolve it before proceeding. Never fabricate artifacts or approvals or waive material user decisions. Resolve or report remaining conflicts; do not edit native skills.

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
| Independent Product Experience Review (applicable UI changes only) | MUST (UI) | MUST (UI) | MUST (UI) |
| Independent Pre-PR Review | MUST | MUST | MUST |

MUST = required; OPTIONAL = coordinator decides. If brainstorming is selected, follow its design and approval requirements and associated spec/plan steps unless explicitly and validly omitted by this routing; never omit a required stage or material approval. Apply these independent gates at every level:
- Spec Review for every formal spec before implementation planning.
- Plan Review for every formal plan before coding.
- Pre-PR Review of the full branch diff before opening/submitting any PR. If no PR is being opened, this gate remains pending, not waived.

**Product Experience Review (UI)** is REQUIRED at every W level for software changes affecting user-facing UI appearance or interaction. After functional verification and before Pre-PR Review or declaring delivery complete, exercise the affected running product and obtain independent visual review via `review-routing`. Reuse valid evidence for the same revision and scope; reverify affected behavior after changes.

Re-review materially revised artifacts. Brief acceptance checklists, investigation notes and informal W1 outlines are not formal specs/plans; never relabel substantive artifacts to evade review. Preserve other required reviews, user decisions, approvals, acceptance criteria and CI. Never claim unperformed verification. When no formal spec is required or produced, writing-plans may cite confirmed user requirements or an accessible requirements record as its source of truth, including for its Spec reference and Global Constraints; do not create a formal spec solely to satisfy the native plan template, and preserve applicable human approvals.

**Progressive elaboration.** Specs MUST define requirements, acceptance criteria, constraints, material design decisions, contracts, invariants, risks and feasibility at the minimum sufficient depth. Leave routine implementation decisions to planning and code. Plans MUST define executable tasks, dependencies, necessary interfaces, requirement coverage and verification; leave routine code bodies to implementers. Include code, exact signatures, test assertions or algorithm details only to the extent needed for current-stage contracts, feasibility, unambiguous tasks or material risk control. Implementation supplies actual code and test evidence; Pre-PR assesses the delivered diff. These boundaries override conflicting native `brainstorming`, `writing-plans` and execution defaults, not required design decisions, approvals, TDD, verification or review gates.

## 4. Preferred Engineering Practices (SHOULD, all levels)

Default to the following when applicable; this explicit SHOULD policy overrides stricter native defaults for selecting these practices, including TDD and delegation. Deviate for concrete task constraints, unavailable capabilities or disproportionate overhead, not convenience or W level. Preserve required behavioral verification and project rules. No routine exception log required.

- `test-driven-development`: behavioral changes and bugs; prefer failing tests first, not artificial tests for cosmetic changes.
- `using-git-worktrees`: dedicated worktree per independent task; reuse suitable existing isolation and preserve other work.
- Hybrid 3-path execution routing (`subagent-driven-development` / `executing-plans` / Orca / `run_workflow`): the assigned CEO / Coordinator sets acceptance criteria, decomposes work, selects resources, models and effort, and chooses by task shape. Use actual Orca Task/Dispatch or native subagent assignments to identify workers. Workers resolve technical details within scope and return concise evidence. Escalate scope, cross-task dependencies and material decisions to the coordinator:
  - *Path A (Default for coupled, localized slices and read/analysis fan-out):* Native subagents or `run_workflow` for delegated work, direct execution (`executing-plans`) for ordinary sessions and workers within their assignment (note `run_workflow` `share` workspaces are removed on completion, so durable edits require commit push or explicit patch handoff; `branch` persistence/cleanup remains unverified).
  - *Path B (Isolated, cross-agent, cross-model, or recoverable parallel work):* Orca `orchestration` (`worker-start` with `new-child` worktrees, explicit `--agent`/`--model`/`--effort`, `--deps`, `--retry-of`).
  - *Path C (Optional async/event-driven watching):* Orca `Automations` (use only verified reliable capabilities; `watch-pr` requires an explicit bot GitHub connector, and treat `--precheck` as convenience only unless scheduled launch suppression is verified).
  All paths retain applicable TDD, durable project state and mandatory independent reviews regardless of author.
- Batched Human Decision Gate: resolve routine technical choices during planning and independent review; consolidate unresolved subjective product, scope, and risk tradeoffs into one owner decision gate rather than piecemeal interruptions.
- `dispatching-parallel-agents`: parallelize independent tasks safely; avoid overlapping writes and respect dependencies.
- `systematic-debugging`: reproduce failures and address root causes, not speculative fixes.

Apply `engineering-quality` during design and implementation as relevant. For material code changes, complete its applicable quality verification during the required verification stage before Pre-PR Review; supply findings, regression assessment and justified omissions to the reviewer. No additional gate or routine artifact is required.

Choose other skills as needed; follow native requirements subject to the explicit overrides above. Do not fabricate tool use, use read-only OMP reviewers as implementers, or compromise reviewer independence or permissions.

## 5. Reassessment and Review

Reassess on material changes. Upgrade directly as needed; complete newly required stages and gates before affected implementation, reusing valid work. Reduce provisional levels only before substantive design or implementation, based on evidence; never downgrade or split tasks to evade gates, blockers or budgets.

**Autonomous Recovery:** Own technical blocker resolution within authorized scope. Reassess and adapt the approach when review stagnates. Escalate to the owner only when recovery exceeds granted authority. Never bypass review limits or mandatory gates.

When fixes fail to converge, reassess root cause, necessity, scope and strategy before continuing. Obtain user decisions on material scope changes or unresolved requirements. A genuinely new, explicitly approved scope may have new gates; preserve prior records and budgets.

W levels select stages; L tiers select text reviewers independently. Product Experience Review is a distinct review type, not an L tier. Follow `review-routing` for all required reviews, including applicable subagent reviews, budgets, escalation, PASS, BLOCKED and record retention. For required independent review gates, review-routing takes precedence over native Superpowers self-review fallbacks, no-re-review instructions and parked-blocker exits; a single independent whole-branch review may satisfy both Superpowers Final Review and Pre-PR Review when scope, reviewed revision, coverage, independence and verification match. Reuse equivalent verification evidence for the same revision and scope; rerun affected checks after material changes. Do not add reviews solely because of W level or reset existing budgets. Do not add orchestration hooks, duplicate tracking systems or state machines. The durable project records in Section 6 are required where applicable, not additional review gates.

## 6. Persistent Project State and Session Lifecycle

**Scope.** For W3 work and other substantial multi-step, cross-session or phased project tasks, the coordinator MUST maintain recoverable state. Simple, self-contained tasks need no separate state documents or handoffs. Reuse authoritative requirements, Spec/Plan, ROADMAP, PROJECT_STATUS, DECISION_LOG and progress records; MUST fill missing responsibilities, not duplicate them. Keep their locations discoverable from the project entry point; MUST version suitable non-sensitive records in Git and use controlled durable storage with evidence references for private or large material. Coordinate concurrent updates and retain decision/change history. MUST NOT store authentication secrets or publish private requirements, resource or infrastructure details without authorization.

**Durable records.** Before affected execution, MUST preserve the user's effective original requirements and material additions, scope, acceptance criteria, authorizations, prohibitions, budgets and changes with provenance, effective scope and superseded requirements; MUST NOT infer expanded authorization from ambiguity. Preserve exact relevant wording or a durable accessible original; summaries MUST NOT replace it. Exclude secrets and mark necessary redactions. Maintain project goals, research/product intent, architecture, material decisions and rationale, verified and disproved findings, and constraints. Track phase/package, completed and pending work, acceptance and evidence locations, actual Git branch/commit/PR and review state (including consumed rounds, current pool attempts, blocked selections and approved limits), resource usage and remaining budgets by unit, blockers/attempts and next action. Mark estimates and unknowns; never invent availability, consent or completion.

**Work packages.** Before bulk execution of large, multi-phase or context-heavy work, MUST split into coherent recoverable packages with ID, objective/scope, requirement mapping, dependencies, deliverables, acceptance criteria, authorization and resource limits, applicable checks/reviews, Git/PR strategy and handoff destination/stop criteria. Reuse plans for these fields; MUST verify requirement coverage and dependencies, recording deferred, rejected or pending-approval requirements. Independent large packages SHOULD run in separate sessions; tightly coupled bounded tasks MAY share one; justify deviations for independent large packages. MUST respect owner-approved concurrency and separate write ownership. MUST NOT omit requirements, bypass gates or reset budgets by splitting work. MUST NOT start an unauthorized package.

**Start/resume.** Before starting or resuming a substantial package, MUST inspect actual workspace, Git branch/base/commit and PR state (where applicable), read effective requirements/authorizations, package/acceptance, current state and handoff, and relevant decisions and resource/privacy/security constraints. Reconcile discrepancies; stop affected actions if authority or required evidence is missing. Chat history, model memory and compressed summaries are not sufficient authority.

**During execution.** MUST update relevant records when requirements, approvals, material decisions, milestones/experiments, blockers, scope, budgets package/resource status or validated conclusions change, before relying on them. MUST checkpoint relevant state before long-running, irreversible or materially resource-consuming actions. Do not defer all persistence to session end. When compaction is detected or reported, MUST reload effective requirements/authorization, package/acceptance, state, resource/privacy/security limits and important decisions before affected work resumes. If continuity is uncertain, perform the same recovery before consequential actions. Do not assume reliable compaction detection or add unofficial hooks.

**Handoff and completion.** Before ending or intentionally transferring substantial work (or at the earliest safe checkpoint on interruption), MUST persist actual progress, pending items, decisions/evidence, resource use and remaining limits, authorization/blockers, Git/PR and review status, and a directly actionable next step or resume instruction. MUST meet acceptance criteria (or obtain explicit approval of revised criteria), complete applicable checks and independent reviews, and finish durable handoff before claiming package completion; interrupted or incomplete work MUST remain IN_PROGRESS/BLOCKED as appropriate, with pending gates and dirty/untracked WIP recorded; preserve authorized WIP without forcing a commit or merge. Preserve existing approval and review budgets. When an authorized work package completes verification, independent review, and durable state updates, advance continuously to the next explicitly authorized work package within standing scope/budget limits unless an explicit owner milestone, merge/approval gate, or authorization boundary is reached (never bypassing gates, resetting budgets, or inferring expanded authorization). MUST reassess session suitability at package boundaries, before major reads/experiments and before account/agent/environment changes. If remaining context is known or reasonably expected to be insufficient for the next large package, MUST hand off at a safe boundary and continue in a fresh session; automatic context compaction is a safety net, not a target. MUST stop at the authorized package boundary; continue to another independent package only if explicitly authorized. Do not introduce additional hard thresholds. These records do not create separate PRs, approvals or review gates; existing project and formal-artifact gates still apply.
