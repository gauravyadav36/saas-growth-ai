import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "src"))
from saas_growth.agents import BaseAgent  # noqa: E402


class TestA09(unittest.TestCase):
    def test_runs_and_validates(self):
        r = BaseAgent('A09').run('test objective')
        self.assertEqual(r.validate(), [])


if __name__ == '__main__':
    unittest.main()
