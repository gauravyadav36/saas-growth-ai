"""Tool / integration registry. Mock connectors by default.
Real connectors need credentials (env/secret manager) that are never
assumed and never exposed to an LLM. Permission check before every call.
"""
from __future__ import annotations

import os
import time

CONNECTORS = {
    "web_search": {"env": "SEARCH_API_KEY", "kind": "research"},
    "browser_read": {"env": None, "kind": "research"},
    "seo": {"env": "AHREFS_API_KEY", "kind": "seo"},          # or Semrush/GSC
    "analytics": {"env": "GA4_CREDENTIALS", "kind": "analytics"},
    "product_analytics": {"env": "POSTHOG_API_KEY", "kind": "analytics"},
    "crm": {"env": "HUBSPOT_ACCESS_TOKEN", "kind": "crm"},
    "advertising": {"env": "GOOGLE_ADS_DEVELOPER_TOKEN", "kind": "ads"},  # + Meta Ads token
    "email": {"env": "RESEND_API_KEY", "kind": "email"},
    "github": {"env": "GITHUB_TOKEN", "kind": "dev"},
    "stripe": {"env": "STRIPE_SECRET_KEY", "kind": "billing"},
}


class ToolRegistry:
    def __init__(self, agent_tools: dict[str, list[str]]):
        self.agent_tools = agent_tools
        self._last_call: dict[str, float] = {}
        self.min_interval_s = 0.0

    def status(self) -> dict:
        return {name: {"kind": c["kind"],
                       "connected": bool(c["env"] and os.environ.get(c["env"])),
                       "mode": "real" if (c["env"] and os.environ.get(c["env"])) else "mock"}
                for name, c in CONNECTORS.items()}

    def call(self, agent_id: str, tool: str, operation: str, payload: dict | None = None) -> dict:
        if tool not in CONNECTORS:
            raise KeyError(f"unknown tool {tool}")
        if tool not in self.agent_tools.get(agent_id, []):
            raise PermissionError(f"{agent_id} is not authorized for tool {tool}")
        now = time.time()
        if now - self._last_call.get(tool, 0) < self.min_interval_s:
            raise RuntimeError(f"rate limit: {tool}")
        self._last_call[tool] = now
        env = CONNECTORS[tool]["env"]
        if not env or not os.environ.get(env):
            return {"tool": tool, "operation": operation, "mode": "mock",
                    "data": None,
                    "note": f"No credentials configured ({env or 'n/a'}); mock result, no external call made."}
        # Real connector implementations plug in here per provider docs.
        return {"tool": tool, "operation": operation, "mode": "real-configured",
                "data": None, "note": "Credentials present; provider client not yet wired for this operation."}
