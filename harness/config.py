"""Configurazione di runtime dell'harness.

Qui si trovano solo valori di *configurazione*: le manopole che chi usa
l'harness può regolare senza modificare il codice. Le costanti che
definiscono il comportamento (es. BUDGET_HIT_MESSAGE, AGENTS_MD_TEMPLATE)
restano nei rispettivi moduli, perché fanno parte di ciò che l'harness *è*,
non dei valori che gli capita di usare.

Il modello non si imposta qui: viene scelto all'avvio da
harness/model_selector.py, tramite le variabili *_MODEL nel file .env.
"""

# -- Limiti del ciclo ReAct --
# Numero massimo di cicli di chiamate ai tool per ogni turno dell'utente.
# Raggiunto il limite, l'harness obbliga il modello a riassumere quanto fatto
# e a restituire il controllo all'utente, invece di proseguire all'infinito.
STEP_BUDGET: int = 25


# -- Timeout dei tool (in secondi) --
# Tempo massimo di esecuzione di un singolo comando. È più lungo per bash
# (che svolge lavoro vero, come eseguire script) che per git (che su un
# repository locale dovrebbe essere sempre veloce).
BASH_TIMEOUT: int = 60
GIT_TIMEOUT: int = 10


# -- Policy dei comandi Bash --
# Attenzione: la policy controlla solo la prima parola di ogni segmento di
# una catena (&&, ||, ;, |). È un filtro, non un confine di sicurezza: con
# `python` permesso, uno script può comunque cancellare file o avviare altri
# programmi. L'isolamento vero è dato dal container, ma workspace/ resta
# modificabile anche sull'host.

# Allow-list: i comandi permessi. Se è vuota, la policy è permissiva: passa
# tutto ciò che non è nella deny-list.
#ALLOW_LIST: set[str] = {"python", "python3", "ls", "cat","hostname"}
ALLOW_LIST: set[str] = {
    # Interpreti e gestori di pacchetti
    "python", "python3", "pip", "pip3",
    # Ispezione di base dei file
    "ls", "cat", "wc", "grep", "find", "head", "tail",
    # Strumenti di rete (l'agente può voler prima sondare l'URL)
    "curl",
    # Informazioni di sistema
    "which", "echo", "pwd",
    # Git: l'agente dovrebbe comunque preferire i tool git_*
    "git",
}

# Deny-list: i comandi vietati. Se è vuota, non vieta nulla.
# Ha la precedenza: un comando presente in entrambe le liste viene rifiutato
# ("fail closed", cioè nel dubbio si blocca).
# Finché la allow-list non è vuota, tutto ciò che non vi compare è già
# bloccato: per i comandi qui sotto cambia solo il messaggio di errore.
DENY_LIST: set[str] = {"rm", "sudo", "chmod", "chown", "mv", "cp", "kill", "shutdown", "reboot", "dd", "mkfs", "mount", "umount", "iptables", "systemctl", "service", "telinit", "init", "halt", "poweroff"}


# -- Configurazione della sandbox --
# Immagine Docker usata dal tool bash per eseguire i comandi in un container.
# Ora è attiva l'immagine personalizzata, che include Python, Node, git, curl,
# jq e ripgrep. Va prima creata da harness/sandbox/Dockerfile:
#   docker build -f harness/sandbox/Dockerfile -t lor-agent-harness:0.1 .
# L'alternativa commentata è python:3.12-slim, l'immagine pubblica ufficiale:
# contiene Python, ma non gli altri strumenti.
#SANDBOX_IMAGE: str = "python:3.12-slim"
SANDBOX_IMAGE: str = "lor-agent-harness:0.1"

# Percorso in cui il workspace è montato nel container; è la directory di
# lavoro di tutti i comandi bash. È un bind mount della cartella workspace/
# dell'host: i file scritti qui compaiono anche sull'host.
SANDBOX_WORKSPACE_PATH: str = "/workspace"

# Secondi di attesa massima perché il container, una volta creato, raggiunga
# lo stato "running". Oltre questo limite l'avvio fallisce con un errore
# esplicito. Il download di un'immagine non ancora presente non rientra in
# questo tempo: avviene prima, durante la creazione del container.
SANDBOX_STARTUP_TIMEOUT: int = 30

# Prefisso dei nomi dei container. All'avvio serve a trovare e rimuovere
# quelli rimasti orfani da sessioni precedenti.
# Attenzione: vengono rimossi tutti i container con questo prefisso, compresi
# quelli di un'altra sessione dell'harness ancora attiva.
SANDBOX_CONTAINER_PREFIX: str = "sandbox-agent-harness-"


# -- Ricerca web --
# Numero predefinito di risultati restituiti per ogni ricerca. Il modello può
# cambiarlo con l'argomento max_results del tool web_search. Cinque è un
# compromesso: abbastanza contesto per essere utile, senza gonfiare la
# risposta.
WEB_SEARCH_MAX_RESULTS: int = 5
