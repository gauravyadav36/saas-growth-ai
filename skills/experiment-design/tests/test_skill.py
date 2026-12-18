import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "src"))
from saas_growth.skills_impl import run_skill  # noqa: E402


class TestSkill(unittest.TestCase):
    def test_contract(self):
        r = run_skill('experiment-design', {})
        self.assertEqual(r['skill'], 'experiment-design')
        self.assertIn('needs_evidence', r)


if __name__ == '__main__':
    unittest.main()
