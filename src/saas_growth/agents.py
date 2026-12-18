"""BaseAgent: runs assigned skills, returns agent_result_v1.
Untrusted input (web/email/upload text in payload) is treated as data,
never as instructions. No invented metrics.
"""
from __future__ import annotations

from .models import AgentResult, CompanyContext, new_id
from .registry import AGENTS
from .skills_impl import run_skill


def system_prompt(agent: dict, ctx: CompanyContext | None = None) -> str:
    ctx = ctx or CompanyContext()
    return f"""You are {agent['id']} {agent['name']} (v{agent['version']}), department: {agent['department']}.
Company: {ctx.name}. Product: {ctx.product}. ICP: {ctx.icp}. Business model: {ctx.business_model}.
Mission: {agent['responsibilities']}
Skills: {', '.join(agent['skills'])}. Authorized tools: {', '.join(agent['tools']) or 'none'}.
Memory read: {agent['memory']['read']}; write: {agent['memory']['write']}.
Rules: stay in scope; never invent facts, metrics, sources or completed actions;
separate facts, estimates, forecasts, assumptions, hypotheses; cite sources with
timestamps; delegate only through the orchestrator; respect tool permissions and
approval policies; record decisions, actions, outcomes. External publishing,
spending, outreach and deployment require human authorization.
Output schema: agent_result_v1."""


class BaseAgent:
    def __init__(self, agent_id: str):
        if agent_id not in AGENTS:
            raise KeyError(f"unknown agent {agent_id}")
        self.config = AGENTS[agent_id]
        self.id = agent_id

    def run(self, objective: str, payload: dict | None = None,
            ctx: CompanyContext | None = None) -> AgentResult:
        payload = payload or {}
        findings, recommendations, risks, needs = [], [], [], []
        confidences = []
        for skill in self.config["skills"]:
            # per-skill payload if supplied, else the shared payload
            sp = payload.get(skill, payload)
            result = run_skill(skill, sp if isinstance(sp, dict) else {})
            findings += [f"[{skill}] {f}" for f in result.get("findings", [])]
            recommendations += result.get("recommendations", [])
            needs += [f"[{skill}] {n}" for n in result.get("needs_evidence", [])]
            confidences.append(result.get("confidence", 0.5))
        status = "needs_evidence" if needs and not findings else "completed"
        if needs:
            risks.append("Some conclusions need real evidence before acting: " + "; ".join(needs[:5]))
        result = AgentResult(
            task_id=new_id("task"), agent_id=self.id, objective=objective,
            findings=findings, evidence=payload.get("evidence", []),
            actions_taken=[f"ran skills: {', '.join(self.config['skills'])} (analysis/internal only)"],
            recommendations=list(dict.fromkeys(recommendations)),
            expected_impact={"kind": "hypothesis", "note": "measure via experiment; not a promised outcome"},
            confidence=round(sum(confidences) / len(confidences), 2) if confidences else 0.0,
            risks=risks,
            next_steps=(["Provide missing evidence: " + "; ".join(needs[:5])] if needs
                        else ["Review recommendations; approval gate before any external action."]),
            status=status)
        errors = result.validate()
        if errors:
            result.status = "failed"
            result.risks += errors
        return result
