import unittest
from unittest.mock import Mock, patch

from harness.tools import registry


class BashTest(unittest.TestCase):
    def run_bash(self, result, command="ls"):
        self.sandbox = Mock()
        self.sandbox.execute.return_value = result
        with patch("harness.tools.bash._sandbox", self.sandbox):
            return registry.dispatch("bash", {"command": command})

    def test_runs_in_sandbox(self):
        self.assertEqual(self.run_bash((0, "example.txt\n", "")), "example.txt")
        self.sandbox.execute.assert_called_once_with("ls")

    def test_failure_marker(self):
        self.assertEqual(self.run_bash((2, "", "boom")), "[bash exit 2] boom")

    def test_timeout_message(self):
        self.assertIn("[bash timeout after", self.run_bash((124, "", "")))

    def test_policy_blocks_before_sandbox(self):
        self.assertIn("deny-list", self.run_bash((0, "", ""), "ls && rm -rf /"))
        self.sandbox.execute.assert_not_called()

    def test_sandbox_not_initialized(self):
        with patch("harness.tools.bash._sandbox", None):
            self.assertIn("not initialized", registry.dispatch("bash", {"command": "ls"}))
