"""Optional real LangGraph integration.

Install: pip install '.[langgraph]'
Without it, orchestrator.Orchestrator provides the same master/subgraph
semantics offline. This adapter is not faked: it raises if langgraph
is absent.
"""
from __future__ import annotations

from typing import TypedDict

from .agents import BaseAgent
from .registry import SUBGRAPHS


class GrowthState(TypedDict, total=False):
    objective: str
    payload: dict
    results: list
    errors: list


def build_master_graph():
    try:
        from langgraph.graph import END, START, StateGraph  # type: ignore
    except ImportError as exc:
        raise RuntimeError(
            "langgraph is not installed. Run: pip install '.[langgraph]' "
            "or use saas_growth.orchestrator.Orchestrator (offline equivalent)."
        ) from exc

    def make_node(agent_ids):
        def node(state: GrowthState) -> GrowthState:
            results = list(state.get("results", []))
            errors = list(state.get("errors", []))
            for aid in agent_ids:
                try:
                    results.append(BaseAgent(aid).run(
                        state["objective"], state.get("payload") or {}).to_dict())
                except Exception as exc:  # noqa: BLE001
                    errors.append({"agent_id": aid, "error": str(exc)})
            return {"results": results, "errors": errors}
        return node

    graph = StateGraph(GrowthState)
    names = list(SUBGRAPHS)
    for name in names:
        graph.add_node(name, make_node(SUBGRAPHS[name]))
    graph.add_edge(START, names[0])
    for a, b in zip(names, names[1:]):
        graph.add_edge(a, b)
    graph.add_edge(names[-1], END)
    return graph.compile()
