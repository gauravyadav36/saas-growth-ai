# Project Status

Updated: 18 Dec 2026 — MVP built and verified locally. Commit `117dac0` (local git only, NOT pushed).

## Completed (verified by running, not claimed)
- 30 agents (A01–A30, 6 departments × 5) registered with config, system prompt, skills, tools, memory permissions, KPIs, `agent_result_v1` schema. Generated packages in `agents/<slug>/`.
- 40 skills implemented in real deterministic Python (`src/saas_growth/skills_impl.py`), packages in `skills/<name>/`. Missing data → `needs_evidence`, never invented metrics.
- Orchestrator: master graph (all 30 agents) + 6 department subgraphs + 10 core workflows, retries, JSON checkpoints, approval interrupts.
- Policy engine outside the LLM: fail-closed, no self-approval, spend/publish/outreach/deploy need human authorization, idempotency keys.
- Memory: SQLite episodic/semantic/operational + audit + approvals, tenant isolation. PostgreSQL+pgvector migration in `database/migrations/001_init.sql`.
- Tool registry with mock connectors (GSC/GA4/PostHog/HubSpot/Ads/Ahrefs/Semrush/Stripe/Resend/GitHub); permission-checked, labelled mock.
- API: stdlib server running today (`/health /agents /skills /workflows /integrations /approvals /run/workflow /run/master /actions/request`); FastAPI factory included for when `fastapi` is installed.
- LangGraph adapter (`langgraph_adapter.py`) builds a real StateGraph when `langgraph` is installed; raises honestly when absent.
- Next.js dashboard skeleton (`apps/dashboard/`), Dockerfile, docker-compose (api+worker+pgvector+redis), GitHub Actions CI, evaluation runner.
- Tests: **17/17 unit tests pass**; **agent evals 30/30 pass**; demo workflow `market-opportunity-discovery` completes (5 agents, 0 errors, sample data labelled); API smoke-tested live (`/health` → 30 agents/40 skills/0 registry errors).
- 532 files, 2.2 MB. Zero-dependency core: runs offline at ₹0.

## Not done / pending (needs your choice, credentials, or money)
- GitHub push — no repo named; local commit only. Say "push" + repo name to publish.
- Real company context — demo uses labelled sample SaaS/ICP. Give product, ICP, pricing, website to run real growth work.
- Real connectors + LLM provider — mocks/deterministic skills until you connect accounts/keys (never assumed, never exposed to LLM).
- Running PostgreSQL/Redis/Next.js — schema/compose/skeleton provided; Docker is not installed on this machine, so compose was not executed.
- LangGraph/FastAPI runtime — not installed here; adapters included, core equivalent verified.
- External deployment, ad spend, outreach, publishing — approval-gated by design, none executed.
- Depth phases (spec §16 weeks 3–12): richer per-department logic, observability (Langfuse/OTel), auth/RBAC hardening, dashboard pages per route.

## How to run
```bash
cd ~/workspace/saas-growth-ai
PYTHONPATH=src python3 -m saas_growth.cli demo
PYTHONPATH=src python3 -m saas_growth.cli list-agents
PYTHONPATH=src python3 -m saas_growth.cli serve --port 8000
```
