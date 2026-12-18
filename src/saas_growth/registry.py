"""Canonical registry: 30 agents, 6 departments, 40 skills, 10 workflows.

Single source of truth. Per-agent / per-skill directories are generated
from this file by scripts/generate_registry.py.
"""
from __future__ import annotations

DEPARTMENTS = {
    "strategy": "Strategy and Market Intelligence",
    "content": "Content and Brand",
    "seo": "SEO and Organic Acquisition",
    "paid": "Paid Acquisition and Distribution",
    "product": "Product-Led Growth and Conversion",
    "revenue": "Revenue and Analytics",
}

# id, name, department, responsibilities, skills, tools, kpis
_AGENTS = [
    ("A01", "Chief Growth Officer", "strategy", "Own growth objectives, decompose strategy into tasks, delegate through the orchestrator, coordinate departments, monitor KPIs, validate results, produce executive reports.", ["growth-prioritization", "experiment-design", "cac-ltv-analysis"], ["analytics", "crm"], ["objective_completion", "report_quality"]),
    ("A02", "Market Intelligence", "strategy", "Research markets, estimate market size, analyze demand and trends, identify opportunities.", ["market-research", "market-sizing"], ["web_search", "browser_read"], ["research_quality", "evidence_coverage"]),
    ("A03", "Competitor Intelligence", "strategy", "Discover competitors; compare positioning, pricing, features, acquisition strategies; identify competitive gaps.", ["competitor-analysis", "market-research"], ["web_search", "browser_read"], ["research_quality", "opportunity_identification"]),
    ("A04", "Customer Intelligence", "strategy", "Research ICPs, personas, pain points, voice of customer, segmentation, buying behavior.", ["icp-research", "customer-persona", "voice-of-customer"], ["web_search", "crm"], ["persona_accuracy", "evidence_coverage"]),
    ("A05", "Growth Experimentation", "strategy", "Generate hypotheses, prioritize experiments, design tests, estimate impact, analyze results.", ["experiment-design", "growth-prioritization"], ["analytics", "product_analytics"], ["experiment_velocity", "win_rate"]),
    ("A06", "Content Strategist", "content", "Content strategy, audience mapping, editorial calendars, content portfolio planning.", ["content-strategy", "content-repurposing"], ["analytics", "seo"], ["content_coverage", "pipeline_consistency"]),
    ("A07", "SEO Content Creator", "content", "Produce evidence-based search-focused articles and supporting content.", ["content-generation", "keyword-research"], ["seo", "web_search"], ["content_quality", "organic_conversions"]),
    ("A08", "Conversion Copywriter", "content", "Write landing-page, website, email, advertising and sales copy.", ["copywriting", "brand-guidelines"], ["analytics"], ["conversion_rate", "copy_quality"]),
    ("A09", "Social Media Growth", "content", "Plan social distribution, adapt content to channels, measure engagement and reach.", ["social-distribution", "content-repurposing"], ["analytics"], ["reach", "engagement_quality"]),
    ("A10", "Brand Voice Manager", "content", "Maintain brand voice, messaging consistency, terminology, editorial quality.", ["brand-guidelines", "copywriting"], [], ["brand_consistency", "editorial_quality"]),
    ("A11", "Technical SEO", "seo", "Audit crawling, indexing, site performance, schema, internal links, site architecture.", ["technical-seo", "schema-markup"], ["seo", "browser_read"], ["index_coverage", "audit_fix_rate"]),
    ("A12", "Keyword Intelligence", "seo", "Research keywords, cluster topics, classify search intent.", ["keyword-research", "search-intent"], ["seo"], ["cluster_quality", "intent_accuracy"]),
    ("A13", "Programmatic SEO", "seo", "Create scalable landing pages from verified, genuinely differentiated data.", ["programmatic-seo", "schema-markup"], ["seo"], ["page_quality", "index_rate"]),
    ("A14", "Digital PR and Link Building", "seo", "Identify outreach opportunities, media prospects, legitimate backlink opportunities.", ["link-building", "digital-pr"], ["web_search", "email"], ["prospect_quality", "earned_links"]),
    ("A15", "GEO/AEO", "seo", "Improve discoverability in AI search and answer engines with accurate, well-structured information.", ["geo-aeo", "schema-markup"], ["seo", "web_search"], ["answer_visibility", "citation_accuracy"]),
    ("A16", "Paid Growth Strategist", "paid", "Set paid acquisition strategy, evaluate channel economics, CAC, budget performance.", ["paid-media-strategy", "cac-ltv-analysis"], ["advertising", "analytics"], ["cac_efficiency", "budget_accuracy"]),
    ("A17", "Google Ads Manager", "paid", "Analyze and manage authorized Google Ads campaigns.", ["google-ads-optimization"], ["advertising"], ["cac", "conversion_rate"]),
    ("A18", "Meta Ads Manager", "paid", "Analyze and manage authorized Meta campaigns.", ["meta-ads-optimization"], ["advertising"], ["cac", "conversion_rate"]),
    ("A19", "Creative Performance", "paid", "Develop and evaluate creative concepts, variants, performance tests.", ["creative-testing", "copywriting"], ["advertising", "analytics"], ["creative_win_rate", "ctr_quality"]),
    ("A20", "Partnerships and Influencers", "paid", "Identify and manage suitable affiliate, influencer and business partnerships.", ["partnership-management"], ["web_search", "email", "crm"], ["partner_quality", "partner_revenue"]),
    ("A21", "CRO Specialist", "product", "Diagnose conversion barriers, design conversion experiments.", ["cro-analysis", "experiment-design"], ["analytics", "product_analytics"], ["conversion_lift", "experiment_quality"]),
    ("A22", "Landing Page Builder", "product", "Build and improve landing pages in approved environments.", ["landing-page-development", "copywriting"], ["browser_read"], ["page_conversion", "build_quality"]),
    ("A23", "Funnel Optimization", "product", "Analyze journey stages, identify funnel leakage.", ["funnel-analysis"], ["analytics", "product_analytics"], ["funnel_conversion", "leak_identification"]),
    ("A24", "Product Growth", "product", "Improve onboarding, activation, feature adoption, product engagement.", ["onboarding-optimization", "funnel-analysis"], ["product_analytics"], ["activation_rate", "adoption_rate"]),
    ("A25", "Retention and Lifecycle", "product", "Analyze churn, retention, lifecycle messaging, referral opportunities.", ["lifecycle-marketing", "cohort-analysis"], ["crm", "email", "product_analytics"], ["retention_rate", "churn_reduction"]),
    ("A26", "Lead Generation", "revenue", "Discover, enrich and qualify prospects using permitted data sources.", ["lead-generation", "lead-scoring"], ["crm", "web_search"], ["qualified_leads", "lead_quality"]),
    ("A27", "Sales Outreach", "revenue", "Prepare personalized sales outreach, manage approved follow-up workflows.", ["sales-personalization", "lead-scoring"], ["crm", "email"], ["reply_rate", "meeting_rate"]),
    ("A28", "CRM Automation", "revenue", "Maintain CRM data quality, implement authorized CRM workflows.", ["crm-automation"], ["crm"], ["data_quality", "workflow_reliability"]),
    ("A29", "Growth Analytics", "revenue", "Analyze acquisition, CAC, LTV, cohorts, attribution, funnels, KPIs.", ["sql-analytics", "cohort-analysis", "cac-ltv-analysis"], ["analytics", "product_analytics"], ["insight_quality", "measurement_accuracy"]),
    ("A30", "Revenue Intelligence", "revenue", "Monitor MRR/ARR, forecast revenue, identify expansion and revenue opportunities.", ["revenue-forecasting", "cac-ltv-analysis"], ["crm", "analytics"], ["forecast_accuracy", "nrr"]),
]

AGENTS = {}
for _id, _name, _dept, _resp, _skills, _tools, _kpis in _AGENTS:
    AGENTS[_id] = {
        "id": _id, "name": _name, "version": "1.0.0", "department": _dept,
        "responsibilities": _resp, "skills": _skills, "tools": _tools, "kpis": _kpis,
        "memory": {"read": ["company_context", "research_reports"],
                   "write": ["research_reports", "agent_executions"]},
        "autonomy": {"research": True, "create_reports": True,
                     "update_internal_database": True,
                     "publish_external_content": False, "spend_money": False,
                     "send_outreach": False, "deploy_external": False},
        "output_schema": "agent_result_v1",
        "slug": _id + "-" + _name.lower().replace(" ", "-").replace("/", "-"),
    }

SKILLS = [
    "market-research", "market-sizing", "competitor-analysis", "icp-research",
    "customer-persona", "voice-of-customer", "experiment-design",
    "growth-prioritization", "content-strategy", "content-generation",
    "copywriting", "brand-guidelines", "social-distribution",
    "content-repurposing", "technical-seo", "keyword-research",
    "search-intent", "schema-markup", "programmatic-seo", "link-building",
    "digital-pr", "geo-aeo", "paid-media-strategy", "google-ads-optimization",
    "meta-ads-optimization", "creative-testing", "partnership-management",
    "cro-analysis", "landing-page-development", "funnel-analysis",
    "onboarding-optimization", "lifecycle-marketing", "lead-generation",
    "lead-scoring", "sales-personalization", "crm-automation",
    "sql-analytics", "cohort-analysis", "cac-ltv-analysis",
    "revenue-forecasting",
]

# name -> (sequence of agent ids; "A17/A18" means parallel choice, both run in MVP analysis mode)
WORKFLOWS = {
    "market-opportunity-discovery": ["A02", "A03", "A04", "A05", "A01"],
    "content-production": ["A06", "A12", "A07", "A08", "A10", "A11", "A09"],
    "seo-optimization": ["A11", "A12", "A13", "A14", "A15", "A29"],
    "paid-acquisition": ["A29", "A16", "A17", "A18", "A19", "A21", "A01"],
    "lead-generation": ["A04", "A26", "A27", "A28", "A30"],
    "product-activation": ["A29", "A24", "A23", "A21", "A05"],
    "retention-optimization": ["A29", "A25", "A04", "A24", "A28", "A01"],
    "revenue-intelligence": ["A28", "A29", "A30", "A01"],
    "competitor-monitoring": ["A02", "A03", "A05", "A01"],
    "growth-experimentation": ["A01", "A05", "A29", "A01"],
}

SUBGRAPHS = {
    "StrategyGraph": ["A01", "A02", "A03", "A04", "A05"],
    "ContentGraph": ["A06", "A07", "A08", "A09", "A10"],
    "SEOGraph": ["A11", "A12", "A13", "A14", "A15"],
    "PaidGrowthGraph": ["A16", "A17", "A18", "A19", "A20"],
    "ProductGrowthGraph": ["A21", "A22", "A23", "A24", "A25"],
    "RevenueGraph": ["A26", "A27", "A28", "A29", "A30"],
}


def validate_registry() -> list[str]:
    errors = []
    if len(AGENTS) != 30:
        errors.append(f"expected 30 agents, got {len(AGENTS)}")
    if len(SKILLS) != 40:
        errors.append(f"expected 40 skills, got {len(SKILLS)}")
    if len(set(SKILLS)) != 40:
        errors.append("duplicate skill names")
    for dept in DEPARTMENTS:
        members = [a for a in AGENTS.values() if a["department"] == dept]
        if len(members) != 5:
            errors.append(f"department {dept} has {len(members)} agents, expected 5")
    for a in AGENTS.values():
        for s in a["skills"]:
            if s not in SKILLS:
                errors.append(f"{a['id']} references unknown skill {s}")
        if a["autonomy"]["spend_money"] or a["autonomy"]["publish_external_content"]:
            errors.append(f"{a['id']} must not spend/publish autonomously by default")
    used = {s for a in AGENTS.values() for s in a["skills"]}
    # every skill must be assigned to at least one agent
    for s in SKILLS:
        if s not in used:
            errors.append(f"skill {s} is not assigned to any agent")
    for name, seq in WORKFLOWS.items():
        for aid in seq:
            if aid not in AGENTS:
                errors.append(f"workflow {name} references unknown agent {aid}")
    flat = [x for v in SUBGRAPHS.values() for x in v]
    if sorted(flat) != sorted(AGENTS):
        errors.append("subgraphs do not partition the 30 agents exactly once")
    return errors
