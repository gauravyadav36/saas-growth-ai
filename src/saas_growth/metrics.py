"""Growth metrics. Every value is labelled actual / estimate / forecast /
hypothesis. Missing inputs return None — never fabricated."""
from __future__ import annotations


def _safe_div(a, b):
    if a is None or b in (None, 0):
        return None
    return a / b


def compute_metrics(data: dict) -> dict:
    """data keys (all optional): mrr, customers, cac_spend, new_customers,
    arpa_monthly, gross_margin, churned_customers, start_customers,
    expansion_mrr, contraction_mrr, churned_mrr, start_mrr, trials, paid_from_trials"""
    mrr = data.get("mrr")
    cac = _safe_div(data.get("cac_spend"), data.get("new_customers"))
    churn = _safe_div(data.get("churned_customers"), data.get("start_customers"))
    # LTV = ARPA * gross margin / churn (only if all inputs present)
    ltv = None
    if data.get("arpa_monthly") is not None and data.get("gross_margin") is not None and churn:
        ltv = data["arpa_monthly"] * data["gross_margin"] / churn
    nrr = None
    if data.get("start_mrr"):
        nrr = (data["start_mrr"] + data.get("expansion_mrr", 0)
               - data.get("contraction_mrr", 0) - data.get("churned_mrr", 0)) / data["start_mrr"]
    grr = None
    if data.get("start_mrr"):
        grr = (data["start_mrr"] - data.get("contraction_mrr", 0)
               - data.get("churned_mrr", 0)) / data["start_mrr"]
    out = {
        "mrr": mrr,
        "arr": (mrr * 12 if mrr is not None else None),
        "cac": cac,
        "ltv": ltv,
        "ltv_cac_ratio": _safe_div(ltv, cac),
        "cac_payback_months": _safe_div(cac, (data.get("arpa_monthly") or 0) * (data.get("gross_margin") or 0) or None),
        "logo_churn_rate": churn,
        "nrr": nrr,
        "grr": grr,
        "trial_to_paid_rate": _safe_div(data.get("paid_from_trials"), data.get("trials")),
        "kind": data.get("kind", "actual"),
        "missing_inputs": [k for k in ("mrr", "cac_spend", "new_customers", "arpa_monthly",
                                        "gross_margin", "churned_customers", "start_customers")
                           if data.get(k) is None],
    }
    return out
