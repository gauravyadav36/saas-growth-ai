"""Memory layers on SQLite locally; Postgres+pgvector is the target
(database/migrations/001_init.sql). Tenant isolation on every operation.
Layers: working (in-process), episodic, semantic, operational + audit + approvals.
"""
from __future__ import annotations

import json
import sqlite3
import threading
import time

from functools import wraps

from .models import new_id


def _locked(fn):
    @wraps(fn)
    def wrapper(self, *args, **kwargs):
        with self._lock:
            return fn(self, *args, **kwargs)
    return wrapper

_SCHEMA = """
CREATE TABLE IF NOT EXISTS episodic (
  id TEXT PRIMARY KEY, company_id TEXT NOT NULL, agent_id TEXT, task_id TEXT,
  kind TEXT, payload TEXT, created_at REAL);
CREATE TABLE IF NOT EXISTS semantic (
  id TEXT PRIMARY KEY, company_id TEXT NOT NULL, title TEXT, body TEXT,
  source TEXT, created_at REAL);
CREATE TABLE IF NOT EXISTS audit_logs (
  id TEXT PRIMARY KEY, company_id TEXT NOT NULL, agent_id TEXT, action TEXT,
  detail TEXT, created_at REAL);
CREATE TABLE IF NOT EXISTS approval_requests (
  id TEXT PRIMARY KEY, company_id TEXT NOT NULL, agent_id TEXT, action TEXT,
  detail TEXT, status TEXT DEFAULT 'pending', decided_by TEXT, created_at REAL);
CREATE INDEX IF NOT EXISTS idx_episodic_company ON episodic(company_id);
CREATE INDEX IF NOT EXISTS idx_semantic_company ON semantic(company_id);
"""


class MemoryStore:
    def __init__(self, path: str = ":memory:"):
        self._lock = threading.RLock()
        self.conn = sqlite3.connect(path, check_same_thread=False)
        self.conn.executescript(_SCHEMA)
        self.working: dict = {}

    # episodic
    @_locked
    def record_execution(self, company_id, agent_id, task_id, result: dict):
        with self._lock:
            self.conn.execute("INSERT INTO episodic VALUES (?,?,?,?,?,?,?)",
                              (new_id("epi"), company_id, agent_id, task_id,
                               "agent_execution", json.dumps(result), time.time()))
            self.conn.commit()

    @_locked
    def executions(self, company_id, limit=50):
        rows = self.conn.execute(
            "SELECT payload FROM episodic WHERE company_id=? ORDER BY created_at DESC LIMIT ?",
            (company_id, limit)).fetchall()
        return [json.loads(r[0]) for r in rows]

    # semantic (keyword search locally; pgvector in production)
    @_locked
    def add_knowledge(self, company_id, title, body, source=""):
        kid = new_id("doc")
        self.conn.execute("INSERT INTO semantic VALUES (?,?,?,?,?,?)",
                          (kid, company_id, title, body, source, time.time()))
        self.conn.commit()
        return kid

    @_locked
    def search_knowledge(self, company_id, query, limit=5):
        rows = self.conn.execute(
            "SELECT title, body, source FROM semantic WHERE company_id=? AND (title LIKE ? OR body LIKE ?) LIMIT ?",
            (company_id, f"%{query}%", f"%{query}%", limit)).fetchall()
        return [{"title": t, "body": b, "source": s} for t, b, s in rows]

    # audit + approvals
    @_locked
    def audit(self, company_id, agent_id, action, detail=""):
        self.conn.execute("INSERT INTO audit_logs VALUES (?,?,?,?,?,?)",
                          (new_id("aud"), company_id, agent_id, action, detail, time.time()))
        self.conn.commit()

    @_locked
    def audit_log(self, company_id, limit=100):
        rows = self.conn.execute(
            "SELECT agent_id, action, detail, created_at FROM audit_logs "
            "WHERE company_id=? ORDER BY created_at DESC LIMIT ?", (company_id, limit)).fetchall()
        return [{"agent_id": a, "action": ac, "detail": d, "created_at": t} for a, ac, d, t in rows]

    @_locked
    def request_approval(self, company_id, agent_id, action, detail=""):
        rid = new_id("apr")
        self.conn.execute("INSERT INTO approval_requests VALUES (?,?,?,?,?,'pending',NULL,?)",
                          (rid, company_id, agent_id, action, detail, time.time()))
        self.conn.commit()
        return rid

    @_locked
    def decide_approval(self, company_id, request_id, decided_by, approve: bool):
        if not decided_by:
            raise ValueError("decided_by (human) is required")
        cur = self.conn.execute(
            "UPDATE approval_requests SET status=?, decided_by=? WHERE id=? AND company_id=? AND status='pending'",
            ("approved" if approve else "rejected", decided_by, request_id, company_id))
        self.conn.commit()
        return cur.rowcount == 1

    @_locked
    def pending_approvals(self, company_id):
        rows = self.conn.execute(
            "SELECT id, agent_id, action, detail FROM approval_requests "
            "WHERE company_id=? AND status='pending'", (company_id,)).fetchall()
        return [{"id": i, "agent_id": a, "action": ac, "detail": d} for i, a, ac, d in rows]
