"""Real implementations for all 40 skills. Deterministic, offline, no LLM.

Contract: run_skill(name, payload) -> dict with at least
{skill, findings, recommendations, confidence, needs_evidence}.
Missing data is reported, never invented.
"""
from __future__ import annotations

import html
import json
import math
import re
from collections import Counter

from .metrics import compute_metrics


def _out(skill, findings=None, recommendations=None, confidence=0.6, needs=None, **extra):
    d = {"skill": skill, "findings": findings or [], "recommendations": recommendations or [],
         "confidence": confidence, "needs_evidence": needs or []}
    d.update(extra)
    return d


def _need(skill, payload, keys):
    missing = [k for k in keys if payload.get(k) in (None, "", [], {})]
    return missing


# --- Strategy -------------------------------------------------------------
def market_research(p):
    notes = p.get("notes") or []
    trends = p.get("trends") or []
    if not notes and not trends:
        return _out("market-research", needs=["market notes or trend sources with URLs + timestamps"],
                    recommendations=["Collect primary sources before sizing or positioning claims."], confidence=0.2)
    return _out("market-research",
                findings=[f"{len(notes)} research notes, {len(trends)} trend signals supplied"],
                recommendations=["Triangulate each claim across 2+ independent sources."],
                evidence=[n.get("source", "unsourced") if isinstance(n, dict) else "note" for n in notes])


def market_sizing(p):
    miss = _need("market-sizing", p, ["total_accounts", "annual_price"])
    if miss:
        return _out("market-sizing", needs=miss, confidence=0.2,
                    recommendations=["Provide total_accounts and annual_price; do not guess TAM."])
    tam = p["total_accounts"] * p["annual_price"]
    sam = tam * p.get("serviceable_fraction", 1.0)
    som = sam * p.get("obtainable_fraction", 0.0)
    return _out("market-sizing", confidence=0.7, kind="estimate",
                findings=[f"TAM={tam:,.0f}", f"SAM={sam:,.0f}", f"SOM={som:,.0f}"],
                tam=tam, sam=sam, som=som,
                recommendations=["Show fractions and sources next to every number."])


def competitor_analysis(p):
    comps = p.get("competitors") or []
    if not comps:
        return _out("competitor-analysis", needs=["competitor list with pricing/features/positioning"], confidence=0.2)
    ours = set(p.get("our_features") or [])
    gaps, findings = [], []
    for c in comps:
        feats = set(c.get("features") or [])
        findings.append(f"{c.get('name','?')}: price={c.get('price','unknown')}, features={len(feats)}")
        gaps += [f"{c.get('name','?')} has '{f}' we lack" for f in sorted(feats - ours)]
    return _out("competitor-analysis", findings=findings, gaps=gaps, confidence=0.7,
                recommendations=["Validate gaps with customer evidence before building."])


def icp_research(p):
    segs = p.get("segments") or []
    if not segs:
        return _out("icp-research", needs=["candidate segments with pain, budget, reachability"], confidence=0.2)
    scored = sorted(
        ({"segment": s.get("name"), "score": round(
            0.4 * s.get("pain", 0) + 0.3 * s.get("budget", 0) + 0.3 * s.get("reachability", 0), 2)}
         for s in segs), key=lambda x: -x["score"])
    return _out("icp-research", findings=[f"top segment: {scored[0]['segment']} ({scored[0]['score']}/10)"],
                scored_segments=scored, confidence=0.65)


def customer_persona(p):
    miss = _need("customer-persona", p, ["role", "pains"])
    if miss:
        return _out("customer-persona", needs=miss, confidence=0.2)
    return _out("customer-persona", confidence=0.65,
                persona={"role": p["role"], "pains": p["pains"], "goals": p.get("goals", []),
                         "channels": p.get("channels", []), "evidence": p.get("evidence", [])},
                recommendations=["Attach a real quote/source to each pain; label assumptions."])


def voice_of_customer(p):
    texts = p.get("texts") or []
    if not texts:
        return _out("voice-of-customer", needs=["customer texts (reviews, tickets, interviews)"], confidence=0.2)
    words = Counter(w for t in texts for w in re.findall(r"[a-z]{4,}", t.lower()))
    stop = {"that", "this", "with", "have", "from", "they", "your", "when", "what"}
    top = [(w, c) for w, c in words.most_common(30) if w not in stop][:10]
    return _out("voice-of-customer", findings=[f"top themes: {top}"], themes=top, confidence=0.6)


def experiment_design(p):
    base, mde = p.get("baseline_rate"), p.get("mde_relative")
    if base is None or mde is None:
        return _out("experiment-design", needs=["baseline_rate", "mde_relative"], confidence=0.2)
    p2 = base * (1 + mde)
    # two-proportion sample size per arm, alpha=0.05 two-sided, power=0.8
    za, zb = 1.96, 0.84
    n = ((za + zb) ** 2 * (base * (1 - base) + p2 * (1 - p2))) / max((p2 - base) ** 2, 1e-12)
    return _out("experiment-design", confidence=0.75, sample_size_per_arm=math.ceil(n),
                findings=[f"~{math.ceil(n):,} per arm to detect {mde:.0%} relative lift on {base:.2%} baseline"],
                recommendations=["Pre-register hypothesis, primary metric, guardrails, stop rule."])


def growth_prioritization(p):
    ideas = p.get("ideas") or []
    if not ideas:
        return _out("growth-prioritization", needs=["ideas with impact/confidence/ease (1-10)"], confidence=0.2)
    scored = sorted(({"idea": i.get("name"), "ice": round(
        (i.get("impact", 0) * i.get("confidence", 0) * i.get("ease", 0)) ** (1 / 3), 2)}
        for i in ideas), key=lambda x: -x["ice"])
    return _out("growth-prioritization", ranked=scored, confidence=0.65,
                findings=[f"run first: {scored[0]['idea']} (ICE {scored[0]['ice']})"])


# --- Content --------------------------------------------------------------
def content_strategy(p):
    topics = p.get("topics") or []
    weeks = int(p.get("weeks", 4))
    if not topics:
        return _out("content-strategy", needs=["topics mapped to ICP pains + funnel stage"], confidence=0.2)
    calendar = [{"week": w + 1, "topic": topics[w % len(topics)]} for w in range(weeks)]
    return _out("content-strategy", calendar=calendar, confidence=0.6,
                recommendations=["Every piece needs a search intent, CTA, and distribution plan."])


def content_generation(p):
    miss = _need("content-generation", p, ["topic", "audience"])
    if miss:
        return _out("content-generation", needs=miss, confidence=0.2)
    outline = [f"H1: {p['topic']}", "Problem (with evidence)", "How it works",
               "Worked example", "Common mistakes", "FAQ", "CTA"]
    return _out("content-generation", outline=outline, confidence=0.55,
                draft_status="outline_only",
                recommendations=["Draft from sources; human/brand review before publishing (approval gate)."])


def copywriting(p):
    miss = _need("copywriting", p, ["product", "benefit", "audience"])
    if miss:
        return _out("copywriting", needs=miss, confidence=0.2)
    variants = [
        f"{p['benefit']} — built for {p['audience']}.",
        f"Stop losing time. {p['product']} helps {p['audience']} {p['benefit'].lower()}.",
        f"{p['audience']}: {p['benefit']} without the busywork.",
    ]
    return _out("copywriting", variants=variants, confidence=0.55,
                recommendations=["Test variants; do not claim outcomes you cannot evidence."])


def brand_guidelines(p):
    text = p.get("text") or ""
    banned = p.get("banned_words") or ["synergy", "revolutionary", "game-changing", "guaranteed"]
    hits = [w for w in banned if w.lower() in text.lower()]
    return _out("brand-guidelines", violations=hits, confidence=0.8,
                findings=[f"{len(hits)} banned/hype terms found"] if text else [],
                needs=[] if text else ["text to check"],
                recommendations=["Replace hype with specific, evidenced claims."] if hits else ["On-brand."])


def social_distribution(p):
    miss = _need("social-distribution", p, ["asset_title", "channels"])
    if miss:
        return _out("social-distribution", needs=miss, confidence=0.2)
    plan = [{"channel": c, "format": "native adaptation, not copy-paste",
             "hook": p["asset_title"], "cta": p.get("cta", "read more")} for c in p["channels"]]
    return _out("social-distribution", plan=plan, confidence=0.6,
                recommendations=["Publishing needs approval of exact copy (policy level 3)."])


def content_repurposing(p):
    miss = _need("content-repurposing", p, ["source_title"])
    if miss:
        return _out("content-repurposing", needs=miss, confidence=0.2)
    return _out("content-repurposing", confidence=0.6,
                derivatives=["short video script", "carousel outline", "newsletter section",
                             "thread outline", "FAQ entries"],
                recommendations=["Each derivative must add a new angle, not duplicate text."])


# --- SEO ------------------------------------------------------------------
def technical_seo(p):
    doc = p.get("html") or ""
    if not doc:
        return _out("technical-seo", needs=["page HTML (or connect Search Console / crawler)"], confidence=0.2)
    issues = []
    if not re.search(r"<title>.{10,}</title>", doc, re.I | re.S):
        issues.append("missing/short <title>")
    if "name=\"description\"" not in doc.lower():
        issues.append("missing meta description")
    if len(re.findall(r"<h1", doc, re.I)) != 1:
        issues.append("expected exactly one <h1>")
    imgs = re.findall(r"<img[^>]*>", doc, re.I)
    no_alt = [i for i in imgs if "alt=" not in i.lower()]
    if no_alt:
        issues.append(f"{len(no_alt)} images without alt")
    if "application/ld+json" not in doc:
        issues.append("no structured data (JSON-LD)")
    return _out("technical-seo", issues=issues, confidence=0.8,
                findings=[f"{len(issues)} technical issues found"])


def keyword_research(p):
    kws = p.get("keywords") or []  # [{keyword, volume, difficulty}]
    if not kws:
        return _out("keyword-research", needs=["keyword data from a real source (GSC/Ahrefs/Semrush)"], confidence=0.2)
    clusters = {}
    for k in kws:
        head = k["keyword"].split()[0]
        clusters.setdefault(head, []).append(k)
    ranked = sorted(kws, key=lambda k: -(k.get("volume", 0) / (1 + k.get("difficulty", 50))))
    return _out("keyword-research", clusters={k: [x["keyword"] for x in v] for k, v in clusters.items()},
                top_opportunities=[k["keyword"] for k in ranked[:5]], confidence=0.65)


def search_intent(p):
    kw = (p.get("keyword") or "").lower()
    if not kw:
        return _out("search-intent", needs=["keyword"], confidence=0.2)
    if any(w in kw for w in ("buy", "price", "pricing", "discount", "deal")):
        intent = "transactional"
    elif any(w in kw for w in ("best", "vs", "review", "alternative", "compare")):
        intent = "commercial-investigation"
    elif any(w in kw for w in ("login", "sign in", "official")):
        intent = "navigational"
    else:
        intent = "informational"
    return _out("search-intent", intent=intent, confidence=0.7,
                findings=[f"'{kw}' -> {intent}"])


def schema_markup(p):
    miss = _need("schema-markup", p, ["type", "name"])
    if miss:
        return _out("schema-markup", needs=miss, confidence=0.2)
    obj = {"@context": "https://schema.org", "@type": p["type"], "name": p["name"]}
    for k in ("url", "description", "applicationCategory", "operatingSystem"):
        if p.get(k):
            obj[k] = p[k]
    return _out("schema-markup", json_ld=json.dumps(obj, indent=2), confidence=0.85,
                recommendations=["Only mark up facts visible on the page."])


def programmatic_seo(p):
    rows = p.get("rows") or []
    if not rows:
        return _out("programmatic-seo", needs=["verified, differentiated data rows"], confidence=0.2)
    thin = [r for r in rows if len(str(r.get("unique_value", ""))) < 40]
    return _out("programmatic-seo", confidence=0.65, page_count=len(rows), thin_pages=len(thin),
                findings=[f"{len(rows)} candidate pages, {len(thin)} too thin to publish"],
                recommendations=["Gate publishing on unique value per page; approval required."])


def link_building(p):
    prospects = p.get("prospects") or []
    if not prospects:
        return _out("link-building", needs=["prospect list with relevance/authority"], confidence=0.2)
    scored = sorted(({"site": x.get("site"), "score": round(
        0.6 * x.get("relevance", 0) + 0.4 * x.get("authority", 0), 2)} for x in prospects),
        key=lambda x: -x["score"])
    return _out("link-building", ranked=scored, confidence=0.6,
                recommendations=["Legitimate outreach only; no paid/link-scheme tactics. Sending needs approval."])


def digital_pr(p):
    miss = _need("digital-pr", p, ["story_angle", "evidence"])
    if miss:
        return _out("digital-pr", needs=miss, confidence=0.2)
    return _out("digital-pr", confidence=0.6,
                pitch_outline=[p["story_angle"], "why now", f"evidence: {p['evidence']}", "expert quote offer"],
                recommendations=["No fabricated stats; sending needs approval."])


def geo_aeo(p):
    doc = p.get("html") or p.get("text") or ""
    if not doc:
        return _out("geo-aeo", needs=["page HTML/text to assess answer-engine readiness"], confidence=0.2)
    checks = {
        "has_faq_or_qa": bool(re.search(r"\bFAQ\b|\?", doc)),
        "has_structured_data": "application/ld+json" in doc,
        "has_clear_headings": bool(re.search(r"<h[12]", doc, re.I)) or "\n#" in doc,
        "has_citations": bool(re.search(r"https?://", doc)),
        "concise_answer_blocks": any(40 < len(s) < 320 for s in re.split(r"\n+", doc)),
    }
    score = round(100 * sum(checks.values()) / len(checks))
    return _out("geo-aeo", checks=checks, readiness_score=score, confidence=0.65,
                findings=[f"AI-answer readiness {score}/100"])


# --- Paid -----------------------------------------------------------------
def paid_media_strategy(p):
    m = compute_metrics(p)
    if m["cac"] is None:
        return _out("paid-media-strategy", needs=["cac_spend", "new_customers"], confidence=0.2,
                    recommendations=["No budget recommendation without CAC/LTV evidence."])
    return _out("paid-media-strategy", metrics=m, confidence=0.7,
                findings=[f"CAC={m['cac']:.2f}", f"LTV/CAC={m['ltv_cac_ratio']}"],
                recommendations=["Budget changes are policy level 4: human authorization."])


def _ads_optimization(skill, p):
    camps = p.get("campaigns") or []
    if not camps:
        return _out(skill, needs=[f"{skill} campaign data via authorized connector (mock by default)"],
                    confidence=0.2)
    recs = []
    for c in camps:
        ctr = (c.get("clicks", 0) / c["impressions"]) if c.get("impressions") else None
        cpa = (c["spend"] / c["conversions"]) if c.get("conversions") else None
        if cpa and p.get("target_cpa") and cpa > p["target_cpa"] * 1.5:
            recs.append(f"{c.get('name')}: CPA {cpa:.2f} > 1.5x target — review/pause candidate (approval needed)")
        if ctr is not None and ctr < 0.005:
            recs.append(f"{c.get('name')}: CTR {ctr:.2%} low — creative/audience review")
    return _out(skill, recommendations=recs or ["No threshold breaches found."], confidence=0.7,
                findings=[f"{len(camps)} campaigns analyzed (analysis only, nothing changed)"])


def google_ads_optimization(p):
    return _ads_optimization("google-ads-optimization", p)


def meta_ads_optimization(p):
    return _ads_optimization("meta-ads-optimization", p)


def creative_testing(p):
    variants = p.get("variants") or []  # [{name, impressions, clicks}]
    if len(variants) < 2:
        return _out("creative-testing", needs=["2+ variants with impressions/clicks"], confidence=0.2)
    scored = []
    for v in variants:
        ctr = v["clicks"] / v["impressions"] if v.get("impressions") else 0
        scored.append({"name": v.get("name"), "ctr": round(ctr, 4)})
    scored.sort(key=lambda x: -x["ctr"])
    return _out("creative-testing", ranked=scored, confidence=0.65,
                findings=[f"leading creative: {scored[0]['name']} CTR {scored[0]['ctr']:.2%}"],
                recommendations=["Confirm with significance test before scaling spend."])


def partnership_management(p):
    partners = p.get("partners") or []
    if not partners:
        return _out("partnership-management", needs=["partner candidates with audience fit"], confidence=0.2)
    scored = sorted(({"partner": x.get("name"), "score": round(
        0.5 * x.get("audience_fit", 0) + 0.3 * x.get("trust", 0) + 0.2 * x.get("reach", 0), 2)}
        for x in partners), key=lambda x: -x["score"])
    return _out("partnership-management", ranked=scored, confidence=0.6,
                recommendations=["Contracts/payments need human authorization."])


# --- Product --------------------------------------------------------------
def cro_analysis(p):
    miss = _need("cro-analysis", p, ["visitors", "conversions"])
    if miss:
        return _out("cro-analysis", needs=miss, confidence=0.2)
    rate = p["conversions"] / p["visitors"] if p["visitors"] else 0
    return _out("cro-analysis", conversion_rate=round(rate, 4), confidence=0.7,
                findings=[f"conversion rate {rate:.2%}"],
                recommendations=["Pair with session evidence; test one barrier at a time."])


def landing_page_development(p):
    miss = _need("landing-page-development", p, ["headline", "benefit", "cta"])
    if miss:
        return _out("landing-page-development", needs=miss, confidence=0.2)
    page = ("<!doctype html><html><head><meta charset=\"utf-8\">"
            f"<title>{html.escape(p['headline'])}</title></head><body>"
            f"<h1>{html.escape(p['headline'])}</h1><p>{html.escape(p['benefit'])}</p>"
            f"<button>{html.escape(p['cta'])}</button></body></html>")
    return _out("landing-page-development", html=page, confidence=0.7,
                recommendations=["Sandbox build only; publishing needs approval."])


def funnel_analysis(p):
    steps = p.get("steps") or []  # [{name, users}]
    if len(steps) < 2:
        return _out("funnel-analysis", needs=["ordered funnel steps with user counts"], confidence=0.2)
    drops = []
    for a, b in zip(steps, steps[1:]):
        rate = b["users"] / a["users"] if a.get("users") else 0
        drops.append({"from": a["name"], "to": b["name"], "conversion": round(rate, 4),
                      "lost": a["users"] - b["users"]})
    worst = min(drops, key=lambda d: d["conversion"])
    return _out("funnel-analysis", drops=drops, confidence=0.8,
                findings=[f"biggest leak: {worst['from']} -> {worst['to']} ({worst['conversion']:.1%})"])


def onboarding_optimization(p):
    miss = _need("onboarding-optimization", p, ["signups", "activated"])
    if miss:
        return _out("onboarding-optimization", needs=miss, confidence=0.2)
    rate = p["activated"] / p["signups"] if p["signups"] else 0
    return _out("onboarding-optimization", activation_rate=round(rate, 4), confidence=0.7,
                findings=[f"activation {rate:.1%}"],
                recommendations=["Define activation as first value moment; remove steps before it."])


def lifecycle_marketing(p):
    miss = _need("lifecycle-marketing", p, ["segments"])
    if miss:
        return _out("lifecycle-marketing", needs=miss, confidence=0.2)
    plan = [{"segment": s, "message": "value-led, consent-checked",
             "gate": "approval before send"} for s in p["segments"]]
    return _out("lifecycle-marketing", plan=plan, confidence=0.6,
                recommendations=["Validate consent/opt-out before any send."])


# --- Revenue --------------------------------------------------------------
def lead_generation(p):
    leads = p.get("leads") or []
    if not leads:
        return _out("lead-generation", needs=["permitted-source lead list"], confidence=0.2,
                    recommendations=["Only permitted data sources; no scraping against terms."])
    seen, unique = set(), []
    for lead in leads:
        key = (lead.get("email") or lead.get("company") or "").lower()
        if key and key not in seen:
            seen.add(key)
            unique.append(lead)
    return _out("lead-generation", unique_leads=unique, confidence=0.7,
                findings=[f"{len(unique)} unique leads from {len(leads)} supplied"])


def lead_scoring(p):
    leads = p.get("leads") or []
    if not leads:
        return _out("lead-scoring", needs=["leads with fit + engagement signals"], confidence=0.2)
    scored = sorted(({"lead": x.get("name") or x.get("company"), "score": round(
        0.6 * x.get("fit", 0) + 0.4 * x.get("engagement", 0), 2)} for x in leads),
        key=lambda x: -x["score"])
    return _out("lead-scoring", ranked=scored, confidence=0.65)


def sales_personalization(p):
    miss = _need("sales-personalization", p, ["prospect_name", "pain", "proof"])
    if miss:
        return _out("sales-personalization", needs=miss, confidence=0.2)
    draft = (f"Hi {p['prospect_name']}, noticed {p['pain']}. "
             f"We helped a similar team: {p['proof']}. Open to a short look?")
    return _out("sales-personalization", draft=draft, confidence=0.6,
                recommendations=["Draft only — sending outreach needs approval + consent check."])


def crm_automation(p):
    records = p.get("records") or []
    if not records:
        return _out("crm-automation", needs=["CRM records to audit"], confidence=0.2)
    missing_email = sum(1 for r in records if not r.get("email"))
    dupes = len(records) - len({(r.get("email") or "").lower() for r in records if r.get("email")})
    return _out("crm-automation", confidence=0.8,
                findings=[f"{len(records)} records, {missing_email} missing email, {dupes} duplicate emails"],
                recommendations=["CRM writes are policy level 3; dry-run first."])


_ALLOWED_TABLES = {"campaigns", "leads", "revenue_metrics", "growth_tasks", "agent_executions"}
_ALLOWED_COLS = {"id", "name", "status", "created_at", "mrr", "spend", "conversions", "company_id"}


def sql_analytics(p):
    table, cols = p.get("table"), p.get("columns") or ["id"]
    if table not in _ALLOWED_TABLES or any(c not in _ALLOWED_COLS for c in cols):
        return _out("sql-analytics", confidence=0.9,
                    findings=["query rejected: table/column not in allowlist"],
                    recommendations=["Use allowlisted tables/columns; parameterized filters only."])
    limit = min(int(p.get("limit", 100)), 1000)
    return _out("sql-analytics", confidence=0.85,
                query=f"SELECT {', '.join(cols)} FROM {table} WHERE company_id = $1 LIMIT {limit}",
                recommendations=["Tenant filter is mandatory."])


def cohort_analysis(p):
    cohorts = p.get("cohorts") or []  # [{cohort, start, retained:[...]}]
    if not cohorts:
        return _out("cohort-analysis", needs=["cohort start + retained counts per period"], confidence=0.2)
    table = [{"cohort": c.get("cohort"),
              "retention": [round(r / c["start"], 4) if c.get("start") else None
                            for r in c.get("retained", [])]} for c in cohorts]
    return _out("cohort-analysis", table=table, confidence=0.8)


def cac_ltv_analysis(p):
    m = compute_metrics(p)
    if m["cac"] is None or m["ltv"] is None:
        return _out("cac-ltv-analysis", metrics=m, needs=m["missing_inputs"], confidence=0.3,
                    recommendations=["Do not present LTV/CAC until CAC, ARPA, margin, churn are real."])
    return _out("cac-ltv-analysis", metrics=m, confidence=0.75,
                findings=[f"CAC={m['cac']:.2f} LTV={m['ltv']:.2f} ratio={m['ltv_cac_ratio']:.2f}"])


def revenue_forecasting(p):
    series = p.get("mrr_series") or []
    if len(series) < 3:
        return _out("revenue-forecasting", needs=["3+ months of real MRR"], confidence=0.2,
                    recommendations=["No forecast from invented revenue."])
    n = len(series)
    xs = list(range(n))
    mx, my = sum(xs) / n, sum(series) / n
    slope = sum((x - mx) * (y - my) for x, y in zip(xs, series)) / sum((x - mx) ** 2 for x in xs)
    intercept = my - slope * mx
    horizon = int(p.get("horizon_months", 3))
    forecast = [round(intercept + slope * (n + i), 2) for i in range(horizon)]
    return _out("revenue-forecasting", forecast_mrr=forecast, kind="forecast", confidence=0.55,
                findings=[f"linear trend slope {slope:,.2f}/month; forecast labelled forecast, not actual"])


SKILL_FUNCTIONS = {
    "market-research": market_research, "market-sizing": market_sizing,
    "competitor-analysis": competitor_analysis, "icp-research": icp_research,
    "customer-persona": customer_persona, "voice-of-customer": voice_of_customer,
    "experiment-design": experiment_design, "growth-prioritization": growth_prioritization,
    "content-strategy": content_strategy, "content-generation": content_generation,
    "copywriting": copywriting, "brand-guidelines": brand_guidelines,
    "social-distribution": social_distribution, "content-repurposing": content_repurposing,
    "technical-seo": technical_seo, "keyword-research": keyword_research,
    "search-intent": search_intent, "schema-markup": schema_markup,
    "programmatic-seo": programmatic_seo, "link-building": link_building,
    "digital-pr": digital_pr, "geo-aeo": geo_aeo,
    "paid-media-strategy": paid_media_strategy,
    "google-ads-optimization": google_ads_optimization,
    "meta-ads-optimization": meta_ads_optimization,
    "creative-testing": creative_testing, "partnership-management": partnership_management,
    "cro-analysis": cro_analysis, "landing-page-development": landing_page_development,
    "funnel-analysis": funnel_analysis, "onboarding-optimization": onboarding_optimization,
    "lifecycle-marketing": lifecycle_marketing, "lead-generation": lead_generation,
    "lead-scoring": lead_scoring, "sales-personalization": sales_personalization,
    "crm-automation": crm_automation, "sql-analytics": sql_analytics,
    "cohort-analysis": cohort_analysis, "cac-ltv-analysis": cac_ltv_analysis,
    "revenue-forecasting": revenue_forecasting,
}


def run_skill(name: str, payload: dict | None = None) -> dict:
    if name not in SKILL_FUNCTIONS:
        raise KeyError(f"unknown skill: {name}")
    return SKILL_FUNCTIONS[name](payload or {})
