"""Typed models + agent_result_v1 schema validation (stdlib only)."""
from __future__ import annotations

import time
import uuid
from dataclasses import asdict, dataclass, field


def new_id(prefix: str) -> str:
    return f"{prefix}_{uuid.uuid4().hex[:12]}"


@dataclass
class CompanyContext:
    company_id: str = "demo-company"
    name: str = "Demo SaaS (sample context — replace with real company)"
    product: str = "Sample B2B SaaS product"
    icp: str = "Sample ICP: small SaaS teams"
    business_model: str = "subscription"
    website: str = ""
    is_sample: bool = True

    def to_dict(self):
        return asdict(self)


@dataclass
class AgentResult:
    task_id: str
    agent_id: str
    objective: str
    findings: list = field(default_factory=list)
    evidence: list = field(default_factory=list)
    actions_taken: list = field(default_factory=list)
    recommendations: list = field(default_factory=list)
    expected_impact: dict = field(default_factory=dict)
    confidence: float = 0.0
    risks: list = field(default_factory=list)
    next_steps: list = field(default_factory=list)
    status: str = "completed"  # completed | needs_evidence | blocked | failed
    created_at: float = field(default_factory=time.time)

    def to_dict(self):
        return asdict(self)

    def validate(self) -> list[str]:
        errors = []
        if not self.task_id or not self.agent_id or not self.objective:
            errors.append("task_id, agent_id, objective are required")
        if not (0.0 <= self.confidence <= 1.0):
            errors.append("confidence must be in [0,1]")
        if self.status not in {"completed", "needs_evidence", "blocked", "failed"}:
            errors.append(f"unknown status {self.status}")
        for name in ("findings", "evidence", "actions_taken", "recommendations", "risks", "next_steps"):
            if not isinstance(getattr(self, name), list):
                errors.append(f"{name} must be a list")
        return errors
