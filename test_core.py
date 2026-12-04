import unittest
from core import lint_dockerfile

class TestDockerLinter(unittest.TestCase):
    def test_secure_vs_insecure(self):
        bad = lint_dockerfile("FROM ubuntu:latest\nADD . /app")
        self.assertLess(bad["score"], 70)
        good = lint_dockerfile("FROM python:3.12-slim\nCOPY . /app\nUSER appuser")
        self.assertEqual(good["score"], 100)

if __name__ == "__main__":
    unittest.main()
