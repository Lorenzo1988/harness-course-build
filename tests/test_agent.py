import io
import unittest
from types import SimpleNamespace
from unittest.mock import Mock, patch

from harness import agent


def response(text=None, command=None):
    calls = []
    if command:
        function = SimpleNamespace(name="bash", arguments=agent.json.dumps({"command": command}))
        calls.append(SimpleNamespace(id=command, function=function))
    message = SimpleNamespace(content=text, tool_calls=calls)
    return SimpleNamespace(choices=[SimpleNamespace(message=message)])


class AgentTest(unittest.TestCase):
    def setUp(self):
        # Replace the Docker sandbox so the tests don't need a daemon, and
        # the consolidation step so they never touch the real AGENTS.md.
        for name in ("Sandbox", "set_sandbox", "_consolidate_memory"):
            patcher = patch.object(agent, name)
            setattr(self, name, patcher.start())
            self.addCleanup(patcher.stop)

    def tearDown(self):
        # Every run, including failing ones, must start and stop the sandbox.
        sandbox = self.Sandbox.return_value
        sandbox.start.assert_called_once_with()
        self.set_sandbox.assert_called_once_with(sandbox)
        sandbox.stop.assert_called_once_with()

    def test_budget_summary_and_next_turn(self):
        client = Mock()
        create = client.chat.completions.create
        create.side_effect = [
            response(command=f"echo {i}") for i in range(agent.STEP_BUDGET + 1)
        ] + [response("Riepilogo"), response(command="pwd"), response("Fine")]
        with (
            patch.object(agent, "select_model", return_value=(client, "test")),
            patch.object(agent, "load_agents_md", return_value=""),
            patch.object(agent.registry, "dispatch", return_value="ok") as dispatch,
            patch("builtins.input", side_effect=["Inizia", "Continua", "exit"]),
            patch("sys.stdout", new_callable=io.StringIO) as output,
        ):
            agent.run()
        self.assertEqual(dispatch.call_count, agent.STEP_BUDGET + 1)
        dispatch.assert_called_with("bash", {"command": "pwd"})
        summary = create.call_args_list[-3].kwargs
        self.assertEqual(summary["tool_choice"], "none")
        history = create.call_args.kwargs["messages"]
        self.assertIn({"role": "system", "content": agent.BUDGET_HIT_MESSAGE}, history)
        self.assertIn({"role": "assistant", "content": "Riepilogo"}, history)
        self.assertIn("Riepilogo", output.getvalue())
        self._consolidate_memory.assert_called_once_with(history, client, "test")

    def test_empty_final_message(self):
        client = Mock()
        client.chat.completions.create.return_value = response()
        with (
            patch.object(agent, "select_model", return_value=(client, "test")),
            patch.object(agent, "load_agents_md", return_value=""),
            patch("builtins.input", return_value="Inizia"),
            patch("sys.stdout", new_callable=io.StringIO),
            self.assertRaises(RuntimeError),
        ):
            agent.run()

    def test_follow_up_tool_call(self):
        client = Mock()
        client.chat.completions.create.side_effect = [
            response(command="which python"),
            response(command="python --version"),
            response("Uso Python 3.14"),
        ]
        with (
            patch.object(agent, "select_model", return_value=(client, "test")),
            patch.object(agent, "load_agents_md", return_value=""),
            patch.object(agent.registry, "dispatch", side_effect=["/bin/python", "Python 3.14"]) as dispatch,
            patch("builtins.input", side_effect=["Che versione di Python usi?", "exit"]),
            patch("sys.stdout", new_callable=io.StringIO) as output,
        ):
            agent.run()
        self.assertIn("Uso Python 3.14", output.getvalue())
        dispatch.assert_called_with("bash", {"command": "python --version"})
