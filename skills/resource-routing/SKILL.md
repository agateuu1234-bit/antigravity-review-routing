---
name: resource-routing
description: Discover and select existing resources before resource-dependent planning, model/compute/storage selection, deployment, new dependencies or infrastructure, purchases and budget requests.
---

# Resource Routing V1.0.0

Before resource-dependent planning, model/interface/compute/storage selection, deployment, new dependencies or infrastructure, purchases or budget requests, the coordinator MUST read the private authoritative inventory at `~/.local/share/agent-governance/RESOURCE_INVENTORY.md` (or its controlled local target) and relevant usage constraints. Reuse current verified facts within a session; recheck affected facts when conditions change. If missing, establish or reconcile the inventory from confirmed evidence; do not guess availability. Routine use of already selected resources needs no repeated discovery. Independent reviewer selection remains governed by `review-routing`; reviewers MUST NOT inherit private inventory access.

## Inventory

Maintain one local source of truth for subscriptions, tools/providers, account/quota pools, hardware, cloud credits/compute, storage and reusable infrastructure. Record entitlement/ownership separately from verified capability, interface, availability, remaining balance and limits; distinguish owner-confirmed, verified, blocked, exhausted and unverified facts, with evidence/date where known. OMP is a client, not a quota pool. MUST update material changes, including subscription tier, entitlements, cancellations, material quota blocks and recovery; invalidate affected preflight evidence. Record current tiers as dated inventory facts, not routing policy. A new account or provider requires existing applicable authorization. Verify relevant model access, actual account, quota, region, reset, price/credit applicability and permissions before relying on them; mark unobservable values unknown.

## Selection and authorization

Quality First, Resource First, Reuse First, Incremental Cost Last. MUST prefer adequate owned or legitimate free resources and safe reuse over equivalent new purchases/builds. MUST NOT sacrifice required capability, input quality, reliability, compliance or engineering quality to save cost. Consider time and opportunity cost, not cash alone. Distinguish new cash, subscription quota, cloud credit, Colab CU, Flow credits, local hardware and time; record material actual/estimated usage, blockers and limits separately, without treating credits as unlimited or guaranteed free use.

MUST remain within project authorization, budget, service terms, privacy, security and permission controls. Ownership is not permission to upload data, spend money, deploy or operate other devices. MUST NOT incur unauthorized charges or purchase/build redundant equivalents without authorization; obtain approval for material new costs or permissions under GEMINI.md. Verify relevant balances and credit eligibility before material consumption; unknown limits MUST NOT justify unbounded or potentially unauthorized use. Use supported interfaces; MUST evaluate authorized fallback after a resource block and continue unaffected authorized work where feasible. Transient failures do not permanently exclude resources. Before requesting new resources, MUST explain the capability gap, reuse checked, expected benefit, consumption/cost and alternatives.

## Privacy

MUST keep the real inventory outside Git checkouts and cloud sync, with owner-only local access (e.g. mode 0600). Preserve existing controlled connection references locally, not in shared artifacts. MUST NOT store secrets (keys, passwords, tokens, private keys, recovery codes) in it or project state; record credential mechanism/status only. Keep private account/network/host details local and minimize sharing. Supply only necessary, approved redacted resource constraints to project artifacts and reviewers. Do not change existing reviewer profiles, quota policy or runtime isolation through this skill.
