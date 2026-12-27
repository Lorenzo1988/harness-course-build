import json
import time
from pathlib import Path

from harness.config import STEP_BUDGET
from harness.memory import load_agents_md
from harness.model_selector import select_model
from harness.sandbox import Sandbox
from harness.tools import registry
from harness.tools.bash import set_sandbox

# The synthetic system message injected when the step budget is exceeded.
# It tells the model why it's being asked to stop and what shape its
# response should take.
BUDGET_HIT_MESSAGE = """\
You've reached the step budget for this turn (25 tool calls). Do not make
any more tool calls. Instead, respond directly to the user with:

1. What you accomplished in this turn.
2. What remains to be done.
3. What the user should ask next to continue the work.

Your response will be the final message for this turn. The user will
reply to it and you can continue from there.
"""

SYSTEM_PROMPT = (Path(__file__).parent / "prompts" / "system.txt").read_text(encoding="utf-8")

def run():
    """Run the agent's conversation loop until the user quits."""

    selected = select_model()
    if selected is None:
        print("Goodbye.")
        return

    client, model = selected

    # Start the sandbox and wire it into the bash tool. This creates the
    # Docker container, bind-mounts the workspace, and cleans up any orphan
    # containers from prior crashed sessions.
    sandbox = Sandbox()
    sandbox.start()
    set_sandbox(sandbox)

    try:
        messages = [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "system", "content": load_agents_md()},
        ]

        print("Agent ready. Type 'quit' or 'exit' to leave.\n")

        while True:

            # 1. Get input from the user
            user_input = input("you > ").strip()

            # 2. Allow the user to leave cleanly
            if user_input in {"quit", "exit"}:
                print("Goodbye.")
                break

            # Skip empty lines without making a model call
            if not user_input:
                continue

            # 3. Append the user's message to the history
            messages.append({"role": "user", "content": user_input})

            request_started_at = time.perf_counter()
            # Full ReAct dispatch loop — replaces the single-round dispatch
            step_count = 0
            while True:
                response = client.chat.completions.create(
                    model=model,
                    messages=messages,
                    tools=registry.get_schemas(),
                )
                message = response.choices[0].message

                if not message.tool_calls:
                    break

                if step_count >= STEP_BUDGET:
                    messages.append({"role": "system", "content": BUDGET_HIT_MESSAGE})
                    response = client.chat.completions.create(
                        model=model,
                        messages=messages,
                        tools=registry.get_schemas(),
                        tool_choice="none",
                    )
                    message = response.choices[0].message
                    break

                messages.append(message)

                for call in message.tool_calls:
                    arguments = json.loads(call.function.arguments)
                    result = registry.dispatch(call.function.name, arguments)
                    messages.append({
                        "role": "tool",
                        "tool_call_id": call.id,
                        "content": result,
                    })

                step_count += 1

            # After the loop: `message.content` should have real text. If it
            # doesn't, something unexpected happened (rare API edge case or a
            # bug in the loop termination logic). Raise loudly rather than
            # silently substituting a placeholder — silent fallbacks hide real
            # problems and were exactly the 3.3 None-content workaround we're
            # now removing.
            if not message.content:
                raise RuntimeError(
                    "Loop terminated but message.content is empty. "
                    "This shouldn't happen — check the API response and the "
                    "termination logic."
                )

            assistant_text = message.content
            messages.append({"role": "assistant", "content": assistant_text})

            processing_time = time.perf_counter() - request_started_at
            print(f"\nagent > [Tempo di elaborazione: {processing_time:.2f} secondi]\n{assistant_text}\n")
    finally:
        # Tear down the sandbox no matter how run() exits: normal exit,
        # exception or Ctrl-C. Hard crashes are handled by the orphan
        # cleanup in Sandbox.start() on the next session.
        print("Stopping sandbox...")
        sandbox.stop()
        print("Sandbox stopped.")


if __name__ == "__main__":
    run()
