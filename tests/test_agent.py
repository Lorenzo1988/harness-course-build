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
