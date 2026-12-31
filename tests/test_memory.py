import io
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock, patch

from harness import agent
from harness.memory import agents_md
from harness.tools import registry


class MemoryTest(unittest.TestCase):
    def setUp(self):
        # Work on a temporary file, never on the real workspace memory.
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / "AGENTS.md"
        patcher = patch.object(agents_md, "AGENTS_MD_PATH", self.path)
        patcher.start()
        self.addCleanup(patcher.stop)

    def consolidate(self, content):
        client = Mock()
        message = SimpleNamespace(content=content)
        client.chat.completions.create.return_value = SimpleNamespace(
            choices=[SimpleNamespace(message=message)]
        )
        with patch("sys.stdout", new_callable=io.StringIO):
            agent._consolidate_memory([], client, "test")
        return client.chat.completions.create.call_args.kwargs

    def test_remember_every_category(self):
        for category, header in agents_md.CATEGORY_HEADERS.items():
            entry = f"però → {category}"
            registry.dispatch("remember", {"category": category, "entry": entry})
            self.assertIn(f"{header}\n- {entry}\n", agents_md.load_agents_md())

    def test_remember_invalid_category(self):
        result = registry.dispatch("remember", {"category": "x", "entry": "y"})
        self.assertIn("Invalid category", result)

    def test_write_refuses_agents_md(self):
        with patch("pathlib.Path.write_text") as write_text:
            for path in ("AGENTS.md", "./AGENTS.md"):
                result = registry.dispatch("write", {"path": path, "content": ""})
                self.assertIn("memory-managed", result)
        write_text.assert_not_called()

    def test_consolidation_saves_valid_rewrite(self):
        proposed = agents_md.AGENTS_MD_TEMPLATE + "- nuovo\n"
        kwargs = self.consolidate(proposed)
        self.assertEqual(agents_md.load_agents_md(), proposed)
        self.assertEqual((kwargs["model"], kwargs["tool_choice"]), ("test", "none"))

    def test_consolidation_keeps_file_on_bad_output(self):
        before = agents_md.load_agents_md()
        for content in ("## Conventions only", None):
            self.consolidate(content)
            self.assertEqual(agents_md.load_agents_md(), before)
