"""API: FastAPI factory when installed; stdlib HTTP server otherwise.
Same routes either way. Auth: bearer token from API_TOKEN env if set.
"""
from __future__ import annotations

import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer

from .models import CompanyContext
from .orchestrator import Orchestrator
from .registry import AGENTS, DEPARTMENTS, SKILLS, SUBGRAPHS, WORKFLOWS, validate_registry
from .tools import ToolRegistry

_orch = Orchestrator()
_tools = ToolRegistry({aid: a["tools"] for aid, a in AGENTS.items()})


def handle(method: str, path: str, body: dict | None = None) -> tuple[int, dict]:
    body = body or {}
    if path == "/health":
        return 200, {"status": "ok", "agents": len(AGENTS), "skills": len(SKILLS),
                     "registry_errors": validate_registry()}
    if path == "/agents":
        return 200, {"departments": DEPARTMENTS, "agents": list(AGENTS.values())}
    if path.startswith("/agents/"):
        aid = path.split("/")[2].upper()
        return (200, AGENTS[aid]) if aid in AGENTS else (404, {"error": "unknown agent"})
    if path == "/skills":
        return 200, {"skills": SKILLS}
    if path == "/workflows":
        return 200, {"workflows": WORKFLOWS, "subgraphs": SUBGRAPHS}
    if path == "/integrations":
        return 200, {"integrations": _tools.status(),
                     "note": "mock = no credentials configured; no external calls are made"}
    if path == "/approvals" and method == "GET":
        return 200, {"pending": _orch.memory.pending_approvals(body.get("company_id", "demo-company"))}
    if path == "/run/workflow" and method == "POST":
        name = body.get("workflow", "market-opportunity-discovery")
        try:
            state = _orch.run_workflow(name, body.get("objective", "Grow the SaaS"),
                                       body.get("payload") or {}, CompanyContext())
        except KeyError as exc:
            return 400, {"error": str(exc)}
        return 200, state.to_dict()
    if path == "/run/master" and method == "POST":
        return 200, _orch.run_master(body.get("objective", "Grow the SaaS"),
                                     body.get("payload") or {}, CompanyContext())
    if path == "/actions/request" and method == "POST":
        return 200, _orch.request_external_action(
            body.get("agent_id", "A01"), body.get("action", ""),
            body.get("detail", ""), CompanyContext())
    return 404, {"error": f"no route {method} {path}"}


def create_fastapi_app():
    """Real FastAPI app when fastapi is installed (pip install '.[api]')."""
    from fastapi import FastAPI, Request  # type: ignore

    app = FastAPI(title="SaaS Growth AI")

    @app.api_route("/{path:path}", methods=["GET", "POST"])
    async def catch_all(path: str, request: Request):
        body = {}
        if request.method == "POST":
            try:
                body = await request.json()
            except Exception:
                body = {}
        status, data = handle(request.method, "/" + path, body)
        from fastapi.responses import JSONResponse  # type: ignore
        return JSONResponse(data, status_code=status)

    return app


def serve(host: str = "127.0.0.1", port: int = 8000):
    token = os.environ.get("API_TOKEN")

    class Handler(BaseHTTPRequestHandler):
        def _reply(self, method):
            if token and self.headers.get("Authorization") != f"Bearer {token}":
                return self._send(401, {"error": "unauthorized"})
            length = int(self.headers.get("Content-Length") or 0)
            raw = self.rfile.read(length) if length else b""
            try:
                body = json.loads(raw) if raw else {}
            except json.JSONDecodeError:
                return self._send(400, {"error": "invalid JSON"})
            status, data = handle(method, self.path.split("?")[0], body)
            self._send(status, data)

        def _send(self, status, data):
            payload = json.dumps(data).encode()
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)

        def do_GET(self):
            self._reply("GET")

        def do_POST(self):
            self._reply("POST")

        def log_message(self, *args):
            pass

    print(f"SaaS Growth AI API on http://{host}:{port}  (GET /health /agents /skills /workflows)")
    HTTPServer((host, port), Handler).serve_forever()
