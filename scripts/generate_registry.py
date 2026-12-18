#!/usr/bin/env python3
"""Generate agents/<slug>/ and skills/<name>/ from the canonical registry.
Re-run after editing src/saas_growth/registry.py. PYTHONPATH=src python3 scripts/generate_registry.py
"""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from saas_growth.agents import system_prompt  # noqa: E402
from saas_growth.registry import AGENTS, SKILLS  # noqa: E402

ROOT = os.path.join(os.path.dirname(__file__), "..")


def write(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(content)


def yaml_agent(a):
    lines = ["agent:", f"  id: {a['id']}", f"  name: {a['name']}",
             f"  version: {a['version']}", f"  department: {a['department']}",
             "  role:", f"    description: {a['responsibilities']}",
             "  skills:"] + [f"    - {s}" for s in a["skills"]] + \
            ["  tools:"] + [f"    - {t}" for t in a["tools"]] + \
            ["  memory:", "    read:"] + [f"      - {m}" for m in a["memory"]["read"]] + \
            ["    write:"] + [f"      - {m}" for m in a["memory"]["write"]] + \
            ["  autonomy:"] + [f"    {k}: {str(v).lower()}" for k, v in a["autonomy"].items()] + \
            ["  kpis:"] + [f"    - {k}" for k in a["kpis"]] + \
            [f"  output_schema: {a['output_schema']}"]
    return "\n".join(lines) + "\n"


RESULT_SCHEMA = {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "title": "agent_result_v1", "type": "object",
    "required": ["task_id", "agent_id", "objective", "findings", "evidence",
                 "actions_taken", "recommendations", "expected_impact",
                 "confidence", "risks", "next_steps", "status"],
    "properties": {"confidence": {"type": "number", "minimum": 0, "maximum": 1},
                   "status": {"enum": ["completed", "needs_evidence", "blocked", "failed"]}},
}

for a in AGENTS.values():
    d = os.path.join(ROOT, "agents", a["slug"])
    write(os.path.join(d, "agent.yaml"), yaml_agent(a))
    write(os.path.join(d, "system_prompt.md"), system_prompt(a) + "\n")
    write(os.path.join(d, "agent.py"),
          f'""" {a["id"]} {a["name"]} — thin wrapper over the shared BaseAgent."""\n'
          "import os, sys\n"
          'sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "src"))\n'
          "from saas_growth.agents import BaseAgent  # noqa: E402\n\n"
          f'agent = BaseAgent("{a["id"]}")\n')
    write(os.path.join(d, "schemas", "agent_result_v1.json"), json.dumps(RESULT_SCHEMA, indent=2))
    write(os.path.join(d, "tests", "test_agent.py"),
          "import os, sys, unittest\n"
          'sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "src"))\n'
          "from saas_growth.agents import BaseAgent  # noqa: E402\n\n\n"
          f"class Test{a['id']}(unittest.TestCase):\n"
          "    def test_runs_and_validates(self):\n"
          f"        r = BaseAgent('{a['id']}').run('test objective')\n"
          "        self.assertEqual(r.validate(), [])\n\n\n"
          "if __name__ == '__main__':\n    unittest.main()\n")
    write(os.path.join(d, "README.md"),
          f"# {a['id']} {a['name']}\n\nDepartment: {a['department']}\n\n{a['responsibilities']}\n\n"
          f"Skills: {', '.join(a['skills'])}\n\nTools: {', '.join(a['tools']) or 'none'}\n\n"
          f"KPIs: {', '.join(a['kpis'])}\n\nAutonomy: research/report/internal only; "
          "publish/spend/outreach/deploy need human approval.\n")

# registry.yaml
reg = ["agents:"] + [f"  - {{id: {a['id']}, name: {a['name']}, department: {a['department']}, slug: {a['slug']}}}"
                     for a in AGENTS.values()] + \
      ["skills:"] + [f"  - {s}" for s in SKILLS]
write(os.path.join(ROOT, "agents", "registry.yaml"), "\n".join(reg) + "\n")

for s in SKILLS:
    d = os.path.join(ROOT, "skills", s)
    write(os.path.join(d, "SKILL.md"),
          f"# {s}\n\nVersion 1.0.0. Deterministic Python implementation in "
          "`src/saas_growth/skills_impl.py`; this folder is the versioned skill package.\n\n"
          "Contract: `run(payload) -> {skill, findings, recommendations, confidence, needs_evidence}`. "
          "Missing data is reported in `needs_evidence`, never invented.\n")
    write(os.path.join(d, "instructions.md"),
          f"# Instructions — {s}\n\nUse only supplied/verified evidence. Separate facts, estimates, "
          "forecasts and hypotheses. External actions need policy approval.\n")
    write(os.path.join(d, "implementation.py"),
          f'""" {s} — delegates to the tested core implementation."""\n'
          "import os, sys\n"
          'sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "src"))\n'
          "from saas_growth.skills_impl import run_skill  # noqa: E402\n\n\n"
          f"def run(payload=None):\n    return run_skill('{s}', payload or {{}})\n")
    write(os.path.join(d, "input_schema.json"), json.dumps(
        {"title": f"{s}_input", "type": "object", "additionalProperties": True}, indent=2))
    write(os.path.join(d, "output_schema.json"), json.dumps(
        {"title": f"{s}_output", "type": "object",
         "required": ["skill", "findings", "recommendations", "confidence", "needs_evidence"]}, indent=2))
    write(os.path.join(d, "examples", "example.json"), json.dumps({"payload": {}}, indent=2))
    write(os.path.join(d, "tests", "test_skill.py"),
          "import os, sys, unittest\n"
          'sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "src"))\n'
          "from saas_growth.skills_impl import run_skill  # noqa: E402\n\n\n"
          "class TestSkill(unittest.TestCase):\n"
          "    def test_contract(self):\n"
          f"        r = run_skill('{s}', {{}})\n"
          f"        self.assertEqual(r['skill'], '{s}')\n"
          "        self.assertIn('needs_evidence', r)\n\n\n"
          "if __name__ == '__main__':\n    unittest.main()\n")
    write(os.path.join(d, "README.md"), f"# {s}\n\nSee SKILL.md. Run: `from implementation import run; run({{}})`\n")

print(f"generated {len(AGENTS)} agent dirs, {len(SKILLS)} skill dirs")
