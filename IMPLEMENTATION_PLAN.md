# Implementation Plan

Spec: `docs/SPEC.md` (uploaded 18 Dec 2026, user said "Run").

## This run (local MVP, ₹0, no external actions)
1. Foundation: registry, policy engine, memory (SQLite), metrics, tool registry with mocks.
2. All 30 agents registered with config, prompt, skills, tools, memory permissions, KPIs, schemas.
3. All 40 skills implemented in Python with input/output schemas + examples + tests.
4. Master orchestrator + 6 department subgraphs + 10 core workflows, checkpoints, retries, approval interrupts.
5. API (stdlib server now, FastAPI factory when installed), CLI, Next.js dashboard skeleton, Docker/compose, Postgres migration, GitHub Actions CI.
6. Tests (stdlib unittest, no install needed) + a real demo workflow run. Truthful PROJECT_STATUS.md.

## Not in this run (needs your choice / credentials / money)
- GitHub push (no repo named; local git only until you say push).
- External deployment, paid cloud/API costs, ad spend, outreach sending, content publishing.
- Real connectors (GA4/GSC/Ads/HubSpot/Stripe/…) — mocks until you connect accounts.
- LLM provider wiring (OpenAI/Anthropic/OpenRouter key) — skills are deterministic today; LLM layer plugs into the same schemas.
- PostgreSQL/Redis/Next.js running services — schema + compose + skeleton provided; Docker is not installed on this machine.

## Roadmap after MVP (spec §16, planning target not a guarantee)
Weeks 1–2 foundation hardening → 3–4 Strategy (A01–A05) depth → 5–6 Content/SEO → 7–8 Paid → 9–10 Product/Revenue → 11–12 integration, dashboard, observability, deployment readiness.
