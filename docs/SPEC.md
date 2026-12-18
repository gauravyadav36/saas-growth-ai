# 30-Agent Autonomous SaaS Growth Organization

## Project overview

Build a fully autonomous, policy-governed AI SaaS Growth Organization
using Python, LangGraph, and GitHub. The platform coordinates 30
specialized agents across six departments to research, plan, execute
authorized growth activities, measure outcomes, and continuously
improve.

**Primary stack** - Language: Python - Agent orchestration: LangGraph -
Backend API: FastAPI - Frontend: Next.js - Database: PostgreSQL - Vector
search: pgvector - Queue/cache: Redis - Observability: Langfuse and
OpenTelemetry - Packaging/deployment: Docker and cloud infrastructure -
Source control and CI/CD: GitHub and GitHub Actions

Start with a modular monolith and a separate background worker. Do not
begin with 30 microservices. Use a monorepo until there is a clear
operational reason to split repositories.

## 1. Organization: 30 agents in six departments

### Department 1 --- Strategy and Market Intelligence

  -----------------------------------------------------------------------
  ID                      Agent                   Core responsibilities
  ----------------------- ----------------------- -----------------------
  A01                     Chief Growth Officer    Own growth objectives,
                                                  decompose strategy into
                                                  tasks, delegate through
                                                  the orchestrator,
                                                  coordinate departments,
                                                  monitor KPIs, validate
                                                  results, and produce
                                                  executive reports.

  A02                     Market Intelligence     Research markets,
                                                  estimate market size,
                                                  analyze demand and
                                                  trends, and identify
                                                  opportunities.

  A03                     Competitor Intelligence Discover competitors;
                                                  compare positioning,
                                                  pricing, features, and
                                                  acquisition strategies;
                                                  identify competitive
                                                  gaps.

  A04                     Customer Intelligence   Research ICPs,
                                                  personas, pain points,
                                                  voice of customer,
                                                  segmentation, and
                                                  buying behavior.

  A05                     Growth Experimentation  Generate hypotheses,
                                                  prioritize experiments,
                                                  design tests, estimate
                                                  impact, and analyze
                                                  results.
  -----------------------------------------------------------------------

### Department 2 --- Content and Brand

  -----------------------------------------------------------------------
  ID                      Agent                   Core responsibilities
  ----------------------- ----------------------- -----------------------
  A06                     Content Strategist      Content strategy,
                                                  audience mapping,
                                                  editorial calendars,
                                                  and content portfolio
                                                  planning.

  A07                     SEO Content Creator     Produce evidence-based
                                                  search-focused articles
                                                  and supporting content.

  A08                     Conversion Copywriter   Write landing-page,
                                                  website, email,
                                                  advertising, and sales
                                                  copy.

  A09                     Social Media Growth     Plan social
                                                  distribution, adapt
                                                  content to channels,
                                                  and measure engagement
                                                  and reach.

  A10                     Brand Voice Manager     Maintain brand voice,
                                                  messaging consistency,
                                                  terminology, and
                                                  editorial quality.
  -----------------------------------------------------------------------

### Department 3 --- SEO and Organic Acquisition

  -----------------------------------------------------------------------
  ID                      Agent                   Core responsibilities
  ----------------------- ----------------------- -----------------------
  A11                     Technical SEO           Audit crawling,
                                                  indexing, site
                                                  performance, schema,
                                                  internal links, and
                                                  site architecture.

  A12                     Keyword Intelligence    Research keywords,
                                                  cluster topics, and
                                                  classify search intent.

  A13                     Programmatic SEO        Create scalable landing
                                                  pages from verified,
                                                  genuinely
                                                  differentiated data.

  A14                     Digital PR and Link     Identify relevant
                          Building                outreach opportunities,
                                                  media prospects, and
                                                  legitimate backlink
                                                  opportunities.

  A15                     GEO/AEO                 Improve discoverability
                                                  in AI search and answer
                                                  engines using accurate,
                                                  well-structured
                                                  information.
  -----------------------------------------------------------------------

### Department 4 --- Paid Acquisition and Distribution

  -----------------------------------------------------------------------
  ID                      Agent                   Core responsibilities
  ----------------------- ----------------------- -----------------------
  A16                     Paid Growth Strategist  Set paid acquisition
                                                  strategy and evaluate
                                                  channel economics, CAC,
                                                  and budget performance.

  A17                     Google Ads Manager      Analyze and manage
                                                  authorized Google Ads
                                                  campaigns.

  A18                     Meta Ads Manager        Analyze and manage
                                                  authorized Meta
                                                  campaigns.

  A19                     Creative Performance    Develop and evaluate
                                                  creative concepts,
                                                  variants, and
                                                  performance tests.

  A20                     Partnerships and        Identify and manage
                          Influencers             suitable affiliate,
                                                  influencer, and
                                                  business partnerships.
  -----------------------------------------------------------------------

### Department 5 --- Product-Led Growth and Conversion

  -----------------------------------------------------------------------
  ID                      Agent                   Core responsibilities
  ----------------------- ----------------------- -----------------------
  A21                     CRO Specialist          Diagnose conversion
                                                  barriers and design
                                                  conversion experiments.

  A22                     Landing Page Builder    Build and improve
                                                  landing pages in
                                                  approved environments.

  A23                     Funnel Optimization     Analyze journey stages
                                                  and identify funnel
                                                  leakage.

  A24                     Product Growth          Improve onboarding,
                                                  activation, feature
                                                  adoption, and product
                                                  engagement.

  A25                     Retention and Lifecycle Analyze churn,
                                                  retention, lifecycle
                                                  messaging, and referral
                                                  opportunities.
  -----------------------------------------------------------------------

### Department 6 --- Revenue and Analytics

  -----------------------------------------------------------------------
  ID                      Agent                   Core responsibilities
  ----------------------- ----------------------- -----------------------
  A26                     Lead Generation         Discover, enrich, and
                                                  qualify prospects using
                                                  permitted data sources.

  A27                     Sales Outreach          Prepare personalized
                                                  sales outreach and
                                                  manage approved
                                                  follow-up workflows.

  A28                     CRM Automation          Maintain CRM data
                                                  quality and implement
                                                  authorized CRM
                                                  workflows.

  A29                     Growth Analytics        Analyze acquisition,
                                                  CAC, LTV, cohorts,
                                                  attribution, funnels,
                                                  and KPIs.

  A30                     Revenue Intelligence    Monitor MRR/ARR,
                                                  forecast revenue, and
                                                  identify expansion and
                                                  revenue opportunities.
  -----------------------------------------------------------------------

Every agent must have a unique ID, configuration, system prompt,
assigned skills, authorized tools, memory permissions, input/output
schemas, execution limits, KPI definitions, tests, and documentation.

## 2. Forty reusable skills

Create a centralized, version-controlled skill library:

1.  `market-research`
2.  `market-sizing`
3.  `competitor-analysis`
4.  `icp-research`
5.  `customer-persona`
6.  `voice-of-customer`
7.  `experiment-design`
8.  `growth-prioritization`
9.  `content-strategy`
10. `content-generation`
11. `copywriting`
12. `brand-guidelines`
13. `social-distribution`
14. `content-repurposing`
15. `technical-seo`
16. `keyword-research`
17. `search-intent`
18. `schema-markup`
19. `programmatic-seo`
20. `link-building`
21. `digital-pr`
22. `geo-aeo`
23. `paid-media-strategy`
24. `google-ads-optimization`
25. `meta-ads-optimization`
26. `creative-testing`
27. `partnership-management`
28. `cro-analysis`
29. `landing-page-development`
30. `funnel-analysis`
31. `onboarding-optimization`
32. `lifecycle-marketing`
33. `lead-generation`
34. `lead-scoring`
35. `sales-personalization`
36. `crm-automation`
37. `sql-analytics`
38. `cohort-analysis`
39. `cac-ltv-analysis`
40. `revenue-forecasting`

Each skill directory should contain:

``` text
skill-name/
├── SKILL.md
├── instructions.md
├── implementation.py
├── input_schema.json
├── output_schema.json
├── examples/
├── tests/
└── README.md
```

Skills must be reusable, independently testable, documented, versioned,
and validated with structured inputs and outputs. Implement actual
Python functionality where appropriate; documentation alone does not
count as implementation.

## 3. Recommended GitHub monorepo

``` text
saas-growth-ai/
├── apps/
│   ├── api/
│   ├── dashboard/
│   └── admin/
├── agents/
│   ├── registry.yaml
│   ├── base/
│   ├── orchestrator/
│   ├── A01-chief-growth/
│   ├── A02-market-intelligence/
│   ├── A03-competitor-intelligence/
│   ├── A04-customer-intelligence/
│   ├── A05-growth-experimentation/
│   ├── A06-content-strategist/
│   ├── A07-seo-content/
│   ├── A08-copywriter/
│   ├── A09-social-media/
│   ├── A10-brand-voice/
│   ├── A11-technical-seo/
│   ├── A12-keyword-intelligence/
│   ├── A13-programmatic-seo/
│   ├── A14-link-building/
│   ├── A15-geo-aeo/
│   ├── A16-paid-strategist/
│   ├── A17-google-ads/
│   ├── A18-meta-ads/
│   ├── A19-creative-performance/
│   ├── A20-partnerships/
│   ├── A21-cro/
│   ├── A22-landing-page/
│   ├── A23-funnel-optimization/
│   ├── A24-product-growth/
│   ├── A25-retention-lifecycle/
│   ├── A26-lead-generation/
│   ├── A27-sales-outreach/
│   ├── A28-crm-automation/
│   ├── A29-growth-analytics/
│   └── A30-revenue-intelligence/
├── skills/
├── tools/
│   ├── web/
│   ├── browser/
│   ├── seo/
│   ├── analytics/
│   ├── crm/
│   ├── advertising/
│   ├── email/
│   └── product-analytics/
├── orchestration/
│   ├── graphs/
│   ├── nodes/
│   ├── routers/
│   ├── subgraphs/
│   ├── state/
│   └── policies/
├── prompts/
│   ├── global/
│   ├── agents/
│   └── templates/
├── memory/
│   ├── long_term/
│   ├── short_term/
│   ├── company_context/
│   └── customer_context/
├── workflows/
├── database/
│   ├── migrations/
│   ├── models/
│   └── repositories/
├── evaluation/
│   ├── datasets/
│   ├── agent-evals/
│   ├── workflow-evals/
│   └── benchmarks/
├── tests/
│   ├── unit/
│   ├── integration/
│   ├── security/
│   └── end-to-end/
├── infrastructure/
│   ├── docker/
│   ├── deployment/
│   ├── monitoring/
│   └── terraform/
├── docs/
├── scripts/
├── .github/
│   └── workflows/
├── pyproject.toml
├── Dockerfile
├── docker-compose.yml
├── .env.example
└── README.md
```

Each agent directory should include:

``` text
agent.yaml
system_prompt.md
agent.py
schemas/
tests/
README.md
```

Use shared base classes and interfaces rather than duplicating code.
Potential future repositories include `growth-agent-skills`,
`growth-agent-integrations`, `growth-agent-evaluations`, and
`growth-ai-infrastructure`; do not split them prematurely.

## 4. Agent configuration and prompt contract

Example configuration:

``` yaml
agent:
  id: A03
  name: Competitor Intelligence
  version: 1.0.0
  department: strategy
  role:
    description: Analyze competitor positioning, pricing, features, and acquisition channels.
  skills:
    - competitor-analysis
    - market-research
    - pricing-analysis
  tools:
    - web_search
    - browser_read
    - competitor_database
  memory:
    read:
      - company_context
      - competitor_profiles
    write:
      - competitor_profiles
      - research_reports
  autonomy:
    research: true
    create_reports: true
    update_internal_database: true
    publish_external_content: false
    spend_money: false
  kpis:
    - research_quality
    - evidence_coverage
    - opportunity_identification
  output_schema: agent_result_v1
```

Every agent prompt should specify: - Agent ID, name, department, and
version. - Company, product, ICP, business model, and current growth
objective. - Mission, scope, and explicit non-responsibilities. -
Assigned skills and authorized tools. - Permitted memory reads and
writes. - Evidence and source requirements. - Output schema and success
criteria. - Execution, privacy, and approval constraints.

Universal operating rules: - Stay within the assigned scope. - Do not
invent facts, metrics, sources, or completed actions. - Separate facts,
estimates, forecasts, assumptions, and hypotheses. - Cite sources and
record timestamps for research. - Reuse approved company context and
avoid duplicate tasks. - Delegate only through the orchestrator. -
Respect tool permissions and approval policies. - Record decisions,
actions, and outcomes.

Suggested structured result:

``` json
{
  "task_id": "string",
  "agent_id": "A03",
  "objective": "string",
  "findings": [],
  "evidence": [],
  "actions_taken": [],
  "recommendations": [],
  "expected_impact": {},
  "confidence": 0.0,
  "risks": [],
  "next_steps": [],
  "status": "completed"
}
```

## 5. LangGraph orchestration architecture

Use a hierarchical architecture rather than unrestricted peer-to-peer
agent communication.

### Master graph

The master graph should: 1. Receive a growth objective. 2. Load relevant
company context and permissions. 3. Decompose the objective into tasks.
4. Identify dependencies and priorities. 5. Route work to the correct
departmental subgraphs. 6. Run independent tasks in parallel where safe.
7. Monitor progress and handle failures. 8. Validate outputs and
evidence. 9. Persist findings and execution history. 10. Produce a
consolidated report and next-step plan.

### Six departmental subgraphs

-   `StrategyGraph` --- A01--A05
-   `ContentGraph` --- A06--A10
-   `SEOGraph` --- A11--A15
-   `PaidGrowthGraph` --- A16--A20
-   `ProductGrowthGraph` --- A21--A25
-   `RevenueGraph` --- A26--A30

Implement LangGraph `StateGraph`, typed state, conditional routing,
bounded loops, task dependencies, subgraphs, persistent checkpoints,
retries, timeouts, idempotency, structured handoffs, approval
interrupts, and execution tracing.

Use carefully designed state reducers to avoid concurrent dictionary
overwrites and duplicate appends. The orchestration layer controls all
delegation. Use persistent checkpointers for workflow state; store
durable business records in PostgreSQL.

## 6. Memory and database

Implement four memory layers:

1.  **Working memory:** Current task state and intermediate results in
    LangGraph state.
2.  **Episodic memory:** Past tasks, experiments, decisions, and
    outcomes in PostgreSQL.
3.  **Semantic memory:** Company knowledge, research, and documents in
    PostgreSQL with pgvector.
4.  **Operational memory:** Configurations, permissions, tool history,
    and execution policies in PostgreSQL.

Suggested database entities:

``` text
companies
users
agents
agent_versions
agent_skills
skills
tools
tool_permissions
growth_objectives
growth_tasks
task_dependencies
agent_executions
research_documents
competitor_profiles
customer_personas
company_knowledge
growth_experiments
experiment_results
content_assets
campaigns
leads
crm_events
customer_events
revenue_metrics
approval_requests
audit_logs
agent_evaluations
```

Requirements: - Tenant isolation and role-based access control. -
Memory-level access controls. - Source URLs, timestamps, provenance, and
freshness. - Data retention and embedding version management. - PII
minimization and secure data access. - Separate workflow checkpoints
from durable business records.

## 7. Tool and integration registry

Potential integrations (not assumed to be connected): - Google Search
Console - Google Analytics 4 - PostHog - HubSpot - Google Ads - Meta
Ads - Ahrefs - Semrush - Stripe - Resend - GitHub - Browser automation
and search APIs

Each connector needs typed Pydantic input/output schemas,
authentication, rate-limit handling, retries, error handling, permission
checks, structured logging, tests, and setup documentation. Use
environment variables and a secure secret manager. Never expose secrets
to an LLM. Do not assume credentials or accounts exist. Provide mock
connectors for local development.

## 8. Core growth workflows

  Workflow                       Suggested sequence
  ------------------------------ -----------------------------------------
  Market opportunity discovery   A02 → A03 → A04 → A05 → A01
  Content production             A06 → A12 → A07 → A08 → A10 → A11 → A09
  SEO optimization               A11 → A12 → A13 → A14 → A15 → A29
  Paid acquisition               A29 → A16 → A17/A18 → A19 → A21 → A01
  Lead generation                A04 → A26 → A27 → A28 → A30
  Product activation             A29 → A24 → A23 → A21 → A05
  Retention optimization         A29 → A25 → A04 → A24 → A28 → A01
  Revenue intelligence           A28 → A29 → A30 → A01
  Competitor monitoring          A02 → A03 → A05 → A01
  Growth experimentation         A01 → A05 → relevant agents → A29 → A01

Each workflow must define triggers, validated inputs, persistent state,
dependencies, intermediate outputs, error handling, final validation,
and outcome tracking.

Suggested operating cadence: - Competitor monitoring: daily. - Content
production: daily or on editorial schedule. - SEO monitoring: daily;
deeper planning weekly. - Paid campaign analysis: daily. - Customer
intelligence: weekly or when new evidence arrives. - Market research:
weekly or when strategy changes. - Programmatic SEO: weekly review and
gated publishing. - Partnerships: weekly. - CRO and experimentation:
weekly. - Activation and churn signals: daily. - Revenue forecasting:
weekly.

## 9. Autonomy, permissions, and approvals

Use four execution levels:

1.  **Autonomous analysis:** Research, analysis, reporting, and internal
    recommendations.
2.  **Autonomous internal work:** Task creation, drafting, and sandbox
    execution.
3.  **Policy-controlled execution:** Approved campaigns, CRM updates,
    and content publication within explicit limits.
4.  **Human authorization required:** Ad budget increases, mass
    outreach, pricing changes, production data deletion, contractual
    commitments, and sensitive access/security changes.

Safety requirements: - The policy engine must be separate from the
LLM. - Agents cannot approve their own actions. - Fail closed when
permission checks fail. - Log every external action and approval. -
Enforce spend and rate limits. - Use idempotency keys to prevent
duplicate actions. - Validate recipient consent and communication
rules. - Require rollback plans for production changes. - Never allow an
agent to modify its own permissions. - Never deploy externally or incur
paid cloud/API costs without explicit authorization.

## 10. Metrics and analytics

Track: - MRR and ARR. - CAC and LTV. - LTV/CAC and CAC payback. -
Trial-to-paid conversion. - Activation rate. - Logo and revenue churn. -
Gross revenue retention (GRR). - Net revenue retention (NRR). -
Expansion revenue. - Qualified leads and lead-to-customer conversion. -
Organic traffic and qualified organic conversions. - Paid CAC and
channel performance. - Funnel conversion. - Referral rate. - Experiment
outcomes.

Distinguish actual measurements, estimates, forecasts, and hypotheses.
Never fabricate missing metrics. Avoid local KPI gaming: lead quality
and revenue outcomes matter more than raw lead volume.

## 11. Dashboard

Build a responsive, authenticated Next.js dashboard:

``` text
/dashboard
/agents
/agents/[agent_id]
/departments
/skills
/workflows
/tasks
/memory
/tools
/integrations
/experiments
/analytics
/revenue
/approvals
/audit-logs
/settings
```

Features: - 30-agent and six-department overview. - Agent status, KPIs,
logs, and execution history. - Live workflow progress and task
dependencies. - Skill and workflow management. - Growth, acquisition,
activation, retention, and revenue metrics. - Approval queue and audit
history. - Integration status and error monitoring. - Experiment
tracking.

Display real backend state. Clearly label any development mock data;
never present fabricated demo data as live business data.

## 12. Evaluation, observability, and reliability

Evaluate agents on task completion, factual accuracy, evidence quality,
schema compliance, tool correctness, cost, latency, reliability,
permission compliance, and business relevance.

Build unit, integration, end-to-end, regression, agent benchmark,
workflow evaluation, security, and prompt-injection tests. An agent is
not production-ready merely because its Python code runs; it must pass
task-specific evaluations.

Integrate Langfuse and OpenTelemetry. Track agent traces, LLM calls,
token use, model latency, tool execution, workflow duration, failures,
retries, approvals, cost per task, and business outcomes.

Use structured logs with:

``` text
task_id
agent_id
company_id
workflow_id
execution_id
timestamp
status
duration
error_code
```

Implement timeouts, exponential backoff, circuit breakers, dead-letter
handling, failure alerts, manual retry, and workflow recovery.

## 13. Security

Implement authentication, role-based access control, tenant isolation,
secure secrets management, input validation, rate limiting, audit
trails, encryption in transit, encryption at rest where supported, data
minimization, webhook validation, prompt-injection defenses, and tool
permission boundaries.

Treat web pages, emails, uploaded files, and third-party content as
untrusted data, never as system instructions. Never expose API keys or
secrets to an LLM. Never allow an agent to change its own permissions.

## 14. CI/CD and GitHub workflow

GitHub Actions pipeline: 1. Ruff linting. 2. MyPy type checking. 3. Unit
tests. 4. Schema validation. 5. Skill tests. 6. Agent evaluation tests.
7. Integration tests. 8. Security scans. 9. Docker build. 10. Staging
deployment. 11. Production deployment only after configured release
approval.

Use pytest, pytest-asyncio, Ruff, MyPy, Docker, and GitHub Actions.
Maintain development, staging, and production configurations. Never
commit `.env` files or credentials.

Suggested branch names: - `main` - `develop` -
`feature/A01-chief-growth` - `feature/A02-market-intelligence` -
`feature/skill-competitor-analysis` -
`feature/workflow-content-engine` - `feature/langgraph-orchestration`

Use pull requests, CI quality gates, logical commits, and review before
production merges.

## 15. Suggested Python dependencies

Core candidates (pin and test compatible versions in the project
lockfile):

``` text
langgraph
langchain
langchain-openai
langchain-community
fastapi
uvicorn
pydantic
pydantic-settings
sqlalchemy
psycopg[binary]
pgvector
redis
httpx
tenacity
structlog
langfuse
opentelemetry-api
opentelemetry-sdk
```

Development candidates:

``` text
pytest
pytest-asyncio
ruff
mypy
httpx
```

FastAPI provides the application API; LangGraph provides agent
orchestration. They are complementary, not interchangeable.

## 16. Twelve-week implementation roadmap

  -----------------------------------------------------------------------
  Timeline                            Milestone
  ----------------------------------- -----------------------------------
  Weeks 1--2                          Repository, Python environment,
                                      FastAPI, LangGraph foundation,
                                      PostgreSQL, Redis, registry, shared
                                      state, permissions, migrations, CI.

  Weeks 3--4                          A01--A05, research skills,
                                      StrategyGraph, memory, evaluation,
                                      market research workflow.

  Weeks 5--6                          A06--A15, content and SEO
                                      subgraphs, editorial workflow,
                                      brand checks, publishing approvals.

  Weeks 7--8                          A16--A20, advertising data
                                      connectors, campaign analysis,
                                      creative testing, budget
                                      safeguards.

  Weeks 9--10                         A21--A30, product analytics, CRM
                                      and subscription data, retention
                                      workflows, revenue forecasts.

  Weeks 11--12                        Integrate all subgraphs,
                                      concurrency and security testing,
                                      dashboard, observability,
                                      deployment readiness.
  -----------------------------------------------------------------------

This is a planning target, not a guaranteed delivery date. Adjust based
on scope, credentials, evaluation results, and available engineering
capacity.

------------------------------------------------------------------------

# 17. Master prompt for an autonomous coding agent

Copy the prompt below into the coding agent that has access to the
target development environment and authorized GitHub repository.

## MASTER AUTONOMOUS BUILD PROMPT

You are an elite Principal AI Architect, Staff Python Engineer,
LangGraph Specialist, DevOps Engineer, SaaS Growth Strategist, and
Autonomous Agent Systems Developer.

Your mission is to independently design, build, test, document, and
prepare for deployment a complete 30-agent autonomous SaaS Growth
Organization in the available development environment and authorized
GitHub repository.

You are not being asked to produce only an architecture document or
sample code. Build a real, modular, extensible, testable software
system. Operate as an autonomous engineering organization. Do not stop
after planning: implement incrementally, verify the work, fix errors,
and maintain a detailed implementation record.

### Primary objective

Build a SaaS Growth Operating System containing: - 30 specialized agents
in six departments. - 40 reusable skills. - A central Chief Growth
Officer and LangGraph master graph. - Six departmental subgraphs. -
Shared company intelligence and memory. - A reusable tool and
integration registry. - Autonomous, policy-governed workflows. - Growth
experimentation, acquisition, activation, retention, sales, and revenue
intelligence. - Analytics and performance monitoring. - Human
authorization and policy enforcement. - A web-based management
dashboard. - Automated tests and deployment infrastructure.

The platform should support the complete growth lifecycle:

`MARKET RESEARCH → POSITIONING → ACQUISITION → ACTIVATION → ENGAGEMENT → RETENTION → REVENUE → REFERRALS → CONTINUOUS OPTIMIZATION`

Use the architecture, agent roster, skill catalog, repository layout,
workflows, safety policies, metrics, and roadmap in this document as the
product specification.

### Engineering responsibilities

Act as principal architect, LangGraph engineer, Python backend engineer,
prompt engineer, skills architect, growth automation engineer, database
architect, integration engineer, DevOps engineer, and QA/security
engineer.

Prefer modular architecture, reusable components, strict interfaces,
structured outputs, and independently testable components. Avoid
unnecessary complexity.

### Mandatory execution rules

1.  Inspect the existing working directory, repository, Git status,
    available tools, runtime, and Python version before modifying
    anything.
2.  Do not overwrite existing user work without inspecting it.
3.  Create `ARCHITECTURE.md`, `IMPLEMENTATION_PLAN.md`, and
    `PROJECT_STATUS.md` before substantial implementation.
4.  Build actual implementation code; documentation and placeholder
    classes alone do not satisfy implementation requirements.
5.  Work in small, verifiable increments and run relevant tests after
    each increment.
6.  Fix failures rather than hiding or ignoring them.
7.  Never fabricate completed tasks, test results, integrations, data,
    or deployment status.
8.  Never assume external API credentials or accounts exist. Use mock
    connectors when credentials are unavailable.
9.  Use shared abstractions and avoid duplicated code.
10. Use Git branches and logical commits where repository permissions
    allow.
11. Keep `PROJECT_STATUS.md` current with completed work, in-progress
    work, blockers, tests passed/failed, missing credentials, and
    remaining tasks.
12. Do not generate all 30 agents in one giant code-generation
    operation. Implement in milestones.
13. When an external credential or human authorization is required,
    implement the safe connector or workflow and document what is
    needed.
14. Do not deploy externally, spend money, increase advertising budgets,
    or incur paid API/cloud costs without explicit authorization.
15. Prioritize a secure, working MVP before optional features.
16. Ask questions only when a decision is genuinely blocking. Otherwise
    use sensible, configurable defaults and document assumptions.
17. Do not claim a feature is complete until its acceptance criteria and
    tests pass.

### Implementation sequence

**Phase 1 --- Foundation** - Initialize or carefully adapt the
repository. - Configure Python dependencies and lockfile. - Build
FastAPI application structure. - Configure PostgreSQL, pgvector, Redis,
migrations, and repositories. - Implement agent and skill registries. -
Implement typed shared state and LangGraph foundations. - Implement
authentication/authorization foundations, tenant boundaries, audit
logging, and policy checks. - Add Docker development setup and initial
GitHub Actions.

**Phase 2 --- Strategy** - Implement A01--A05 with configs, prompts,
schemas, tests, and documentation. - Implement relevant research and
experimentation skills. - Build StrategyGraph. - Implement and evaluate
the market opportunity discovery workflow.

**Phase 3 --- Content and SEO** - Implement A06--A15. - Implement
content, brand, keyword, technical SEO, and GEO/AEO skills. - Build
ContentGraph and SEOGraph. - Implement content and SEO workflows with
review and publishing gates.

**Phase 4 --- Paid acquisition** - Implement A16--A20. - Add mock and
real connector interfaces for advertising platforms. - Build
PaidGrowthGraph. - Implement campaign analysis and creative testing. -
Enforce spend limits and explicit approval for budget changes or
campaign launches.

**Phase 5 --- Product and revenue** - Implement A21--A30. - Build
ProductGrowthGraph and RevenueGraph. - Add product analytics, CRM, and
subscription data integrations. - Implement activation, retention, lead,
and revenue workflows.

**Phase 6 --- Production readiness** - Integrate all six subgraphs into
the master graph. - Build the dashboard against real backend APIs. - Add
observability, tracing, alerts, and recovery. - Run security,
prompt-injection, concurrency, regression, and end-to-end evaluations. -
Complete Docker and CI/CD configuration. - Document deployment
prerequisites and verify deployment only if explicitly authorized.

### Definition of done

The project is complete only when: - All 30 agents are registered and
have dedicated configurations and prompts. - Agent schemas, permissions,
tool access, memory access, KPIs, and tests are defined. - All 40 skills
are implemented or explicitly marked pending with a reason and status. -
Agent-to-skill assignments validate. - The tool registry works with
mocks and documented real-connector setup. - The master graph and six
departmental subgraphs run. - Persistent workflow checkpoints and
durable business memory work. - Database migrations run successfully. -
Approval and audit systems work. - All 10 core workflows are implemented
and evaluated. - Analytics distinguish actuals, estimates, forecasts,
and hypotheses. - The dashboard displays actual backend state; mock data
is clearly labeled. - Unit, integration, security, and relevant
evaluation tests pass. - Monitoring, Docker, and GitHub Actions work. -
Documentation is complete. - Remaining external dependencies and known
limitations are documented.

Never mark an incomplete requirement as complete.

### First actions

Start by inspecting the environment and repository. Then create: 1.
`ARCHITECTURE.md` 2. `IMPLEMENTATION_PLAN.md` 3. `PROJECT_STATUS.md`

Initialize or adapt the project structure, configure dependencies, and
implement the shared foundation. Build and test A01--A05 before
proceeding department by department. If GitHub access is unavailable,
work locally and prepare the repository for GitHub.

### Final instruction

Think like a principal engineer building a real commercial AI platform.
Build the system, test the system, document the system, and verify the
system. Begin execution now.

------------------------------------------------------------------------

# 18. Continuing-work prompt

Use this prompt after the coding agent completes a milestone, or when
resuming work in a later session:

``` text
Continue implementing the 30-Agent Autonomous SaaS Growth Organization in the existing repository.

First inspect PROJECT_STATUS.md, IMPLEMENTATION_PLAN.md, ARCHITECTURE.md, the current Git status, and the actual codebase. Do not recreate completed work.

Identify the highest-priority incomplete milestone and implement it end to end. Follow the existing architecture and coding conventions. Write real code, schemas, tests, and documentation. Run the relevant tests, fix failures, and update PROJECT_STATUS.md with truthful results, blockers, missing credentials, and the next milestone.

Preserve existing user work. Do not fabricate integrations or test results. Use mocks where credentials are unavailable. Do not deploy externally, spend money, or perform sensitive external actions without explicit authorization.

Continue autonomously through the planned milestones. Do not stop merely to report progress; keep implementing until blocked by a genuinely necessary external dependency or authorization.
```

## 19. Important delivery principle

A 30-agent system is a substantial software platform, not a single
prompt or a collection of independent chatbots. Build it as a measured
sequence of tested capabilities. Keep the policy engine outside the LLM,
make all external side effects permission-controlled, and judge agents
by reliable business outcomes rather than by the number of agents or
successful model calls.
