"""CLI: python -m saas_growth.cli <command>  (PYTHONPATH=src)"""
from __future__ import annotations

import argparse
import json
import sys

from .agents import BaseAgent
from .models import CompanyContext
from .orchestrator import Orchestrator
from .registry import AGENTS, SKILLS, WORKFLOWS, validate_registry
from .skills_impl import SKILL_FUNCTIONS

DEMO_PAYLOAD = {
    "_note": "SAMPLE data for demo only — replace with real company data",
    "total_accounts": 20000, "annual_price": 1200,
    "serviceable_fraction": 0.3, "obtainable_fraction": 0.02,
    "competitors": [{"name": "CompetitorX", "price": 99, "features": ["api", "sso", "reports"]}],
    "our_features": ["api", "reports"],
    "segments": [{"name": "small SaaS teams", "pain": 8, "budget": 6, "reachability": 7}],
    "role": "Head of Growth", "pains": ["manual reporting", "low activation"],
    "ideas": [{"name": "activation checklist", "impact": 8, "confidence": 7, "ease": 8}],
    "baseline_rate": 0.1, "mde_relative": 0.2,
    "notes": [{"source": "sample-note"}], "trends": ["sample trend"],
    "texts": ["reporting is slow and manual", "activation is confusing"],
}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="saas-growth")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("validate")
    sub.add_parser("list-agents")
    sub.add_parser("list-skills")
    sub.add_parser("list-workflows")
    p = sub.add_parser("run-agent"); p.add_argument("agent_id"); p.add_argument("objective")
    p = sub.add_parser("run-workflow"); p.add_argument("workflow"); p.add_argument("objective")
    p = sub.add_parser("demo"); p.add_argument("--workflow", default="market-opportunity-discovery")
    p = sub.add_parser("serve"); p.add_argument("--port", type=int, default=8000)
    args = parser.parse_args(argv)

    if args.cmd == "validate":
        errors = validate_registry()
        missing = [s for s in SKILLS if s not in SKILL_FUNCTIONS]
        print(json.dumps({"agents": len(AGENTS), "skills": len(SKILLS),
                          "workflows": len(WORKFLOWS), "registry_errors": errors,
                          "unimplemented_skills": missing}, indent=2))
        return 1 if errors or missing else 0
    if args.cmd == "list-agents":
        for a in AGENTS.values():
            print(f"{a['id']}  {a['name']:<32} [{a['department']}]  skills={','.join(a['skills'])}")
        return 0
    if args.cmd == "list-skills":
        print("\n".join(SKILLS)); return 0
    if args.cmd == "list-workflows":
        for name, seq in WORKFLOWS.items():
            print(f"{name}: {' -> '.join(seq)}")
        return 0
    if args.cmd == "run-agent":
        print(json.dumps(BaseAgent(args.agent_id.upper()).run(args.objective).to_dict(), indent=2))
        return 0
    if args.cmd == "run-workflow":
        state = Orchestrator().run_workflow(args.workflow, args.objective)
        print(json.dumps(state.to_dict(), indent=2)); return 0
    if args.cmd == "demo":
        print("DEMO with SAMPLE data (labelled sample; no external actions)\n")
        state = Orchestrator().run_workflow(
            args.workflow, "Find the best market opportunity (demo)", DEMO_PAYLOAD, CompanyContext())
        for r in state.results:
            print(f"{r['agent_id']} [{r['status']}] confidence={r['confidence']}")
            for f in r["findings"][:4]:
                print(f"   - {f}")
        print(f"\nWorkflow {args.workflow}: {state.status}, {len(state.results)} agents, "
              f"{len(state.errors)} errors")
        return 0 if not state.errors else 1
    if args.cmd == "serve":
        from .api import serve
        serve(port=args.port); return 0
    return 2


if __name__ == "__main__":
    sys.exit(main())
