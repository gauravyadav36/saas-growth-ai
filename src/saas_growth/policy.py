"""Policy engine — separate from any LLM, fail-closed.

Levels: 1 autonomous analysis, 2 autonomous internal work,
3 policy-controlled execution (explicit limits), 4 human authorization.
"""
from __future__ import annotations

from dataclasses import dataclass, field

LEVEL = {
    "research": 1, "analyze": 1, "report": 1, "recommend": 1,
    "draft": 2, "create_task": 2, "sandbox_execute": 2, "update_internal_database": 2,
    "publish_content": 3, "crm_update": 3, "launch_approved_campaign": 3,
    "increase_budget": 4, "spend_money": 4, "mass_outreach": 4, "send_outreach": 4,
    "change_pricing": 4, "delete_production_data": 4, "sign_contract": 4,
    "change_permissions": 4, "deploy_external": 4, "incur_paid_cost": 4,
}


@dataclass
class PolicyDecision:
    allowed: bool
    level: int
    reason: str
    requires_approval: bool = False


@dataclass
class PolicyEngine:
    spend_limit: float = 0.0          # currency units; 0 = no autonomous spend
    rate_limits: dict = field(default_factory=dict)   # action -> max per run
    _counts: dict = field(default_factory=dict)
    _idempotency_keys: set = field(default_factory=set)

    def check(self, agent_id: str, action: str, *, amount: float = 0.0,
              approved_by: str | None = None, idempotency_key: str | None = None) -> PolicyDecision:
        if action not in LEVEL:
            return PolicyDecision(False, 4, f"unknown action '{action}' — fail closed")
        level = LEVEL[action]
        if idempotency_key and idempotency_key in self._idempotency_keys:
            return PolicyDecision(False, level, "duplicate idempotency key — already executed")
        limit = self.rate_limits.get(action)
        if limit is not None and self._counts.get(action, 0) >= limit:
            return PolicyDecision(False, level, f"rate limit reached for {action}")
        if level <= 2:
            return PolicyDecision(True, level, "autonomous analysis/internal work")
        # level 3/4 need a human approver who is not the agent itself
        if not approved_by:
            return PolicyDecision(False, level, f"{action} requires human authorization", True)
        if approved_by == agent_id:
            return PolicyDecision(False, level, "agents cannot approve their own actions", True)
        if action in {"spend_money", "increase_budget", "incur_paid_cost"} and amount > self.spend_limit and approved_by is None:
            return PolicyDecision(False, level, "amount exceeds autonomous spend limit", True)
        return PolicyDecision(True, level, f"approved by {approved_by}")

    def record(self, action: str, idempotency_key: str | None = None) -> None:
        self._counts[action] = self._counts.get(action, 0) + 1
        if idempotency_key:
            self._idempotency_keys.add(idempotency_key)
