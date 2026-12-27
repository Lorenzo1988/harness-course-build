"""Runtime configuration for the harness.

All values here are *configuration* — knobs someone using the harness
would adjust without changing behavior code. Deep behavioral constants
(e.g., BUDGET_HIT_MESSAGE, AGENTS_MD_TEMPLATE) stay in their behavior
modules, because they're part of what the harness *is*, not values it
happens to use.

The model is not set here: it is chosen at startup by
harness/model_selector.py, using the *_MODEL variables in .env.
"""

# -- ReAct loop bounds --
# Maximum number of tool-call rounds per user turn. When hit, the harness
# forces the model to summarize what it did and hand control back to the
# user, instead of letting the loop run indefinitely.
STEP_BUDGET: int = 25


# -- Tool timeouts (seconds) --
# Per-command execution timeouts. Longer for bash (covers real work like
# installs) than for git (should always be fast on a local repo).
BASH_TIMEOUT: int = 60
GIT_TIMEOUT: int = 10


# -- Bash command policy --
# Allow-list of permitted commands (matched against the first token of
# each chain segment). Empty = permissive: any command not on the
# deny-list is allowed.
ALLOW_LIST: set[str] = {"python", "python3", "ls", "cat"}

# Deny-list of forbidden commands (matched against the first token of
# each chain segment). Empty = no denials.
# Precedence: DENY_LIST wins on conflict. If a command is on both lists,
# it is rejected ("fail closed").
DENY_LIST: set[str] = {"pip", "rm", "sudo", "chmod", "chown", "mv", "cp", "kill", "shutdown", "reboot", "dd", "mkfs", "mount", "umount", "iptables", "systemctl", "service", "telinit", "init", "halt", "poweroff"}
