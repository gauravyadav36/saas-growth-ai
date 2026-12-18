# SaaS Growth AI — 30-Agent Autonomous SaaS Growth Organization

Policy-governed growth organization: **30 agents, 6 departments, 40 skills,
10 workflows**, master orchestrator + 6 subgraphs, approval gates for anything
external (publish / spend / outreach / deploy).

Core runs **offline with zero dependencies** (Python 3.11+ stdlib). LangGraph,
FastAPI, PostgreSQL+pgvector, Redis, Next.js are wired as adapters/skeletons —
see `PROJECT_STATUS.md` for exactly what is real vs pending. No fabricated
metrics: missing data returns `needs_evidence`.

## Quick start
```bash
cd saas-growth-ai
PYTHONPATH=src python3 -m saas_growth.cli validate
PYTHONPATH=src python3 -m saas_growth.cli list-agents
PYTHONPATH=src python3 -m saas_growth.cli demo
PYTHONPATH=src python3 -m saas_growth.cli run-workflow seo-optimization "Improve organic acquisition"
PYTHONPATH=src python3 -m saas_growth.cli serve --port 8000   # GET /health /agents /skills /workflows
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

## Optional installs
```bash
pip install '.[api]'         # FastAPI
pip install '.[langgraph]'   # real LangGraph StateGraph (saas_growth.langgraph_adapter)
pip install '.[db,dev]'      # Postgres/Redis clients, pytest/ruff/mypy
docker compose up            # api + postgres(pgvector) + redis (needs Docker)
```

## Layout
`src/saas_growth/` core · `agents/A01..A30/` generated agent packages ·
`skills/<40>/` generated skill packages · `database/migrations/` Postgres schema ·
`apps/dashboard/` Next.js skeleton · `docs/SPEC.md` original specification ·
`ARCHITECTURE.md`, `IMPLEMENTATION_PLAN.md`, `PROJECT_STATUS.md`.

Regenerate agent/skill folders after registry edits:
`PYTHONPATH=src python3 scripts/generate_registry.py`
