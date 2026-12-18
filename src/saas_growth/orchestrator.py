"""Master graph + 6 department subgraphs.

Hierarchical, orchestrator-controlled delegation (no unrestricted
peer-to-peer). Typed state, retries, JSON checkpoints, approval interrupts.
langgraph_adapter.py builds a real LangGraph StateGraph when installed.
"""
from __future__ import annotations

import json
import os
import time
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field

from .agents import BaseAgent
from .memory import MemoryStore
from .models import CompanyContext, new_id
from .policy import PolicyEngine
from .registry import AGENTS, SUBGRAPHS, WORKFLOWS


@dataclass
class GraphState:
    objective: str
    company_id: str = "demo-company"
    workflow: str = ""
    results: list = field(default_factory=list)      # agent_result_v1 dicts
    errors: list = field(default_factory=list)
    approvals_requested: list = field(default_factory=list)
    started_at: float = field(default_factory=time.time)
    status: str = "running"

    def to_dict(self):
        return {"objective": self.objective, "company_id": self.company_id,
                "workflow": self.workflow, "results": self.results,
                "errors": self.errors, "approvals_requested": self.approvals_requested,
                "started_at": self.started_at, "status": self.status,
                "duration_s": round(time.time() - self.started_at, 3)}


class Orchestrator:
    def __init__(self, memory: MemoryStore | None = None,
                 policy: PolicyEngine | None = None,
                 checkpoint_dir: str | None = None):
        self.memory = memory or MemoryStore()
        self.policy = policy or PolicyEngine()
        self.checkpoint_dir = checkpoint_dir

    def _run_agent(self, agent_id, objective, payload, ctx, retries=1):
        last = None
        for _ in range(retries + 1):
            try:
                return BaseAgent(agent_id).run(objective, payload, ctx)
            except Exception as exc:  # noqa: BLE001 - recorded, not hidden
                last = exc
        raise RuntimeError(f"{agent_id} failed after retries: {last}")

    def run_sequence(self, agent_ids, objective, payload=None, ctx=None,
                     workflow="", parallel=False) -> GraphState:
        ctx = ctx or CompanyContext()
        state = GraphState(objective=objective, company_id=ctx.company_id, workflow=workflow)
        payload = payload or {}

        def one(aid):
            decision = self.policy.check(aid, "analyze")
            if not decision.allowed:
                raise PermissionError(decision.reason)
            result = self._run_agent(aid, objective, payload.get(aid, payload), ctx)
            self.memory.record_execution(ctx.company_id, aid, result.task_id, result.to_dict())
            self.memory.audit(ctx.company_id, aid, "analyze", objective[:200])
            return result.to_dict()

        if parallel:
            with ThreadPoolExecutor(max_workers=min(5, len(agent_ids))) as pool:
                for aid, (ok, val) in zip(agent_ids, pool.map(lambda a: _safe(one, a), agent_ids)):
                    (state.results if ok else state.errors).append(
                        val if ok else {"agent_id": aid, "error": str(val)})
        else:
            for aid in agent_ids:
                ok, val = _safe(one, aid)
                (state.results if ok else state.errors).append(
                    val if ok else {"agent_id": aid, "error": str(val)})
        state.status = "completed" if not state.errors else "completed_with_errors"
        self._checkpoint(state)
        return state

    def run_workflow(self, name, objective, payload=None, ctx=None) -> GraphState:
        if name not in WORKFLOWS:
            raise KeyError(f"unknown workflow {name}; known: {sorted(WORKFLOWS)}")
        return self.run_sequence(WORKFLOWS[name], objective, payload, ctx, workflow=name)

    def run_subgraph(self, name, objective, payload=None, ctx=None) -> GraphState:
        if name not in SUBGRAPHS:
            raise KeyError(f"unknown subgraph {name}; known: {sorted(SUBGRAPHS)}")
        return self.run_sequence(SUBGRAPHS[name], objective, payload, ctx,
                                 workflow=name, parallel=True)

    def run_master(self, objective, payload=None, ctx=None) -> dict:
        """Decompose -> department subgraphs (parallel agents) -> consolidated report."""
        ctx = ctx or CompanyContext()
        departments = {}
        for name in SUBGRAPHS:
            departments[name] = self.run_subgraph(name, objective, payload, ctx).to_dict()
        all_results = [r for d in departments.values() for r in d["results"]]
        return {
            "objective": objective, "company_id": ctx.company_id,
            "is_sample_context": ctx.is_sample,
            "agents_run": len(all_results),
            "needs_evidence": sum(1 for r in all_results if r["status"] == "needs_evidence"),
            "departments": departments,
            "consolidated_recommendations": list(dict.fromkeys(
                rec for r in all_results for rec in r["recommendations"]))[:20],
            "note": "Analysis/internal work only. Publishing, spend, outreach, deploy need human approval.",
        }

    def request_external_action(self, agent_id, action, detail, ctx=None) -> dict:
        """Approval interrupt: external actions never run directly."""
        ctx = ctx or CompanyContext()
        decision = self.policy.check(agent_id, action)
        if decision.allowed:
            return {"allowed": True, "reason": decision.reason}
        rid = self.memory.request_approval(ctx.company_id, agent_id, action, detail)
        self.memory.audit(ctx.company_id, agent_id, f"approval_requested:{action}", detail[:200])
        return {"allowed": False, "requires_approval": True, "approval_id": rid,
                "reason": decision.reason}

    def _checkpoint(self, state: GraphState):
        if not self.checkpoint_dir:
            return
        os.makedirs(self.checkpoint_dir, exist_ok=True)
        path = os.path.join(self.checkpoint_dir, f"{new_id('ckpt')}.json")
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(state.to_dict(), fh, indent=2)


def _safe(fn, arg):
    try:
        return True, fn(arg)
    except Exception as exc:  # noqa: BLE001
        return False, exc
