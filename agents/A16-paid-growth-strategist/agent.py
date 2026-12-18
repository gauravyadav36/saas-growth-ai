""" A16 Paid Growth Strategist — thin wrapper over the shared BaseAgent."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "src"))
from saas_growth.agents import BaseAgent  # noqa: E402

agent = BaseAgent("A16")
