import json
import time

from harness.memory import load_agents_md
from harness.model_selector import select_model
from harness.tools import registry

# Maximum number of tool-call rounds per user turn. When hit, the harness
# forces the model to summarize what it did and hand control back to the
# user, instead of letting the loop run indefinitely.
STEP_BUDGET = 25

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

SYSTEM_PROMPT = """
You are a coding assistant running in a terminal, helping a developer with software engineering tasks.

Be concise. Prefer short, direct answers over long ones. When the user asks for code, return the code with minimal explanation unless they ask for more.

When returning code, use fenced code blocks and specify the language.

You have access to five filesystem tools — read, write, list, mkdir, delete — operating on a workspace directory. Use them whenever a task involves reading, modifying, or organizing files. Paths are relative to
the workspace root. Prefer reading and writing real files over describing them in conversation.


Hai anche a disposizione sei strumenti Git per gestire le versioni del tuo lavoro (git_status, git_diff, git_log, git_commit, git_checkout, git_branch). L'area di lavoro è già inizializzata come repository Git. Segui queste indicazioni per usare Git.
- Esegui commit frequenti. I commit piccoli e mirati sono più facili da annullare.
- Esegui un commit prima di qualsiasi operazione rischiosa, come riscrivere ampie parti del codice, eliminare file o riorganizzare il progetto. Avrai così un punto di ripristino.
- Scrivi messaggi di commit chiari e significativi. Descrivi al presente cosa cambia e perché, ad esempio «aggiunge il modulo di autenticazione degli utenti».
- Usa branch separati per gli esperimenti. Prima di provare un approccio alternativo, crea un branch per mantenere intatta la linea di sviluppo principale.

Usa `bash` per le attività che gli strumenti dedicati non coprono, come eseguire script (`python script.py`, `node script.js`), usare utilità di sistema, installare pacchetti o esplorare l'ambiente. La shell interpreta pipe, redirezioni e concatenazioni di comandi.

Quando possibile, preferisci gli strumenti dedicati perché sono più sicuri, veloci e facili da tracciare. Per leggere un file usa `read` anziché `bash("cat file.md")`. Per creare un commit usa `git_commit` anziché `bash("git commit ...")`.

Ogni chiamata a `bash` parte dalla radice del workspace. Se cambi directory con `cd`, la modifica vale solo per la chiamata corrente.

Il file `AGENTS.md` conserva la memoria del progetto tra le sessioni. Viene caricato automaticamente a ogni avvio. Usa `write` per aggiornarlo quando scopri informazioni utili per le sessioni successive.
- Descrivi il progetto, il suo scopo e chi lo usa.
- Annota le convenzioni, le librerie e lo stile del codice.
- Registra le decisioni e le motivazioni.
- Segnala dipendenze poco evidenti e problemi già incontrati.
- Per le attività in corso, indica i progressi, i file salvati e il prossimo passo. Rimuovi le attività concluse.

Prima di aggiornare `AGENTS.md`, rileggilo con `read`. Mantieni le intestazioni e il contenuto delle altre sezioni. Sostituisci i suggerimenti tra parentesi con informazioni concrete e salva il file completo.
"""

def run():
    """Run the agent's conversation loop until the user quits."""

    selected = select_model()
    if selected is None:
        print("Goodbye.")
        return

    client, model = selected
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


if __name__ == "__main__":
    run()
