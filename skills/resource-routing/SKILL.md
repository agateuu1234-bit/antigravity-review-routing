---
name: resource-routing
description: Discover and select existing resources before resource-dependent planning, model/compute/storage selection, deployment, new dependencies or infrastructure, purchases and budget requests.
---

# Resource Routing V1.2.1

`resource-routing` defines selection, pool-delegation, and authorization principles; `~/.local/share/agent-governance/RESOURCE_INVENTORY.md` holds dated local facts, priorities, reusable UI/runtime toolchains, and constraints; `review-models.yaml` configures independent Reviewer routing.

Before resource-dependent planning, selection, deployment, infrastructure changes, or budget requests, read the local authoritative inventory (reuse verified facts within a session; recheck when conditions change; never guess availability). Reviewers MUST NOT inherit private inventory access.

## Inventory

Maintain one local source of truth outside Git and cloud sync (`0600` owner-only) for subscriptions, pools, hardware, credits, and verified reusable toolchains. Record entitlement separately from verified interface, availability, and limits (`owner-confirmed`, `verified`, `blocked`, `exhausted`, `unverified`, with dates). OMP is a client, not a quota pool. Update material subscription, entitlement, quota-block, or recovery changes and mark unobservable values unknown.

## Selection, Execution Pools & Continuous Authorization

Quality First, Resource First, Reuse First, Incremental Cost Last. Default to already-verified toolchains, solutions, and adequate owned or legitimate free resources; autonomously switch to alternatives within existing authorization and cost limits only when concrete task requirements, confirmed capability limitations, or tool unavailability make the verified option unsuitable, and avoid repeating completed tool-selection research or horizontal benchmarks without new evidence. Record material cash, subscription quota, credit, hardware, and time costs separately; never treat credits as unlimited or silently substitute unverified accounts.

- **Execution pools:** The local inventory ranks primary execution pools and reserved pools. A reserved-pool Coordinator MUST dispatch substantive engineering work to eligible primary Workers via Orca (research, Spec/Plan drafting, code/log analysis, builds, tests, UI capture) and MUST NOT absorb it directly or use native subagents or helpers to bypass this rule. Keep orchestration, targeted evidence inspection, project status/decision records, and authorized delivery with the Coordinator. Route only affected work to another eligible, authorized Worker for a verified capability gap or primary unavailability (never for speed or convenience); pause if no safe route exists. Independent reviews follow `review-routing` regardless of pool ranking.
- **Continuous Authorization & Privacy:** Follow `GEMINI.md` Continuous Authorization boundaries; stay within project authorization, budgets, terms, and security controls. Ownership, subscription, or reviewer eligibility never implies ungranted spending, deployment, device-operation, or data-transfer authority; unknown limits MUST NOT justify unbounded use. Never store secrets in the inventory or project state; share only minimal redacted resource constraints with project artifacts and Reviewers.