import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from harness.tools import registry


class BashTest(unittest.TestCase):
    def test_ls_in_workspace(self):
        with TemporaryDirectory() as directory:
            (Path(directory) / "example.txt").touch()
            with patch("harness.tools.bash.WORKSPACE", Path(directory)):
                self.assertEqual(registry.dispatch("bash", {"command": "ls"}), "example.txt")
