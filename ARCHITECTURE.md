# Architecture — 30-Agent SaaS Growth Organization

Modular monolith + background worker (not 30 microservices). One repo until
there is an operational reason to split.

## Layers
- `src/saas_growth/registry.py` — canonical 30 agents, 6 departments, 40 skills, 10 workflows. Single source of truth; per-agent/per-skill directories are generated from it (`scripts/generate_registry.py`).
- `src/saas_growth/skills_impl.py` — real, deterministic Python implementation for every one of the 40 skills. No LLM required; an LLM provider can be layered on later behind the same schemas.
- `src/saas_growth/agents.py` — `BaseAgent`: runs its assigned skills, returns the structured `agent_result_v1`. Never invents metrics: missing data becomes `needs_evidence`, not a number.
- `src/saas_growth/orchestrator.py` — master graph + 6 department subgraphs, typed state, routing, retries, JSON checkpoints, approval interrupts. `langgraph_adapter.py` builds a real LangGraph `StateGraph` when `langgraph` is installed; the core runs without it so the MVP is testable offline at ₹0.
- `src/saas_growth/policy.py` — policy engine *outside* the LLM. Fail-closed. Agents cannot approve their own actions, cannot modify permissions, spend/outreach/publish/deploy need human authorization, idempotency keys prevent duplicate external actions.
- `src/saas_growth/memory.py` — SQLite locally (working/episodic/semantic/operational layers, tenant isolation, audit log, approvals). `database/migrations/001_init.sql` is the PostgreSQL+pgvector target schema.
- `src/saas_growth/tools.py` — connector registry (GSC, GA4, PostHog, HubSpot, Google/Meta Ads, Ahrefs, Semrush, Stripe, Resend, GitHub). Mock connectors by default; real ones need credentials that are never assumed and never exposed to an LLM.
- `src/saas_growth/api.py` — FastAPI factory when `fastapi` is installed, plus a stdlib HTTP server with the same routes so it runs today with zero installs.
- `apps/dashboard/` — Next.js skeleton reading the API. Mock data is labelled mock; never presented as live business data.

## Autonomy levels (enforced in policy.py)
1. Autonomous analysis — research, analysis, reporting.
2. Autonomous internal work — drafting, task creation, sandbox execution.
3. Policy-controlled execution — only inside explicit limits.
4. Human authorization — budget increases, mass outreach, pricing, deletion, contracts, security changes, external deploy, paid costs.

## Security
Untrusted content (web, email, uploads) is data, never instructions. Secrets come from env/secret manager only. Tenant isolation on every memory read/write. Audit log on every external action and approval.
