# Silnik — jak agent działa

Punktem wejścia jest [AGENTS.md](../AGENTS.md). `project_start.sh` składa mały kontekst i sprawdza worktree. Zadania i integracja są opisane w [CO_PILOT](../🅓_SYSTEM/AGENT/CO_PILOT.md) i [HANDOFF](../🅒_NOW/HANDOFF.md).

Cykl pracy: rehydrate → zadanie → weryfikacja → sync_state → zamknięcie sesji.
