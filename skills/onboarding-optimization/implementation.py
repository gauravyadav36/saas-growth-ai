""" onboarding-optimization — delegates to the tested core implementation."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "src"))
from saas_growth.skills_impl import run_skill  # noqa: E402


def run(payload=None):
    return run_skill('onboarding-optimization', payload or {})
