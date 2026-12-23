# AGENTS — TEMPLE

Alias: `temple`.

## REHYDRATE — mały start

Uruchom `bash '<katalog projektu>/🅓_SYSTEM/AGENT/project_start.sh'`. W worktree użyj ścieżki **z tego worktree**. Komenda działa w Claude Code i Codexie oraz po uruchomieniu spoza katalogu projektu. Rozmowę Claude Code i Codex rozpoznaje sama.

Komenda podaje kolejno pełny Avatar, pełny Workflow, Governance z CO_PILOT §7, sekcję AKTYWNE ZADANIE, TOP-3 BLOCKERS i ŻELAZNE. Sprawdź komplet pakietu pomiędzy `FI_CONTEXT_BEGIN` i `FI_CONTEXT_END` z tym samym SHA-256 oraz wiersz `STAN PRACY`. Pozostałe źródła, decyzje, handoff, pełne lekcje, skille i dowody są czytane na żądanie. Rehydrate kończy się blokiem statusu, po którym czekasz na zadanie.

```text
REHYDRATE: DONE | CORE: Muaddib ACTIVE
LOADED: Avatar + Workflow + Governance + Active task + Blockers + LESSONS(ŻELAZNE)
STAN PRACY: <READY | RECOVERY REQUIRED | BLOCKED>
CURRENT GOAL: <CEL z karty>
NASTĘPNY KROK: <DALEJ z karty, razem z pytaniem do właściciela>
CONF: 0.XX | STUCK: <tak/nie> | ASSUMPTIONS: <lista lub brak>
```

Przy braku wymaganych danych lub błędzie walidacji podaj `REHYDRATE: NEED-DATA`, alias, brakujące źródło i `CONF: 0.00`. Przy `BLOCKED` przejdź do własnego worktree według CO_PILOT §8. Przy odzyskiwaniu najpierw sprawdź zachowaną pracę.

## Wyjątek: tryb review

Zlecone niezależne review: bez rehydrate i persony. Tylko zamknięta lista plików, jeden cel, odczyt.

## Źródła projektu

- [CO_PILOT](🅓_SYSTEM/AGENT/CO_PILOT.md) — zadania, sync_state, skille, governance, praca równoległa i code review.
- [CHECKLIST](🅒_NOW/CHECKLIST.md) — bieżąca karta i spis otwartych zadań. Wymagania i zdarzenia są w `🅑_ROADMAP/TASKS/`.
- [STATE](🅒_NOW/STATE_OF_SYSTEM.md) — fakty i blokery. [HANDOFF](🅒_NOW/HANDOFF.md) — punkt wejścia i gałęzie do scalenia.
- [DECISIONS](🅒_NOW/DECISIONS.md) — trwałe wybory. [LESSONS](LESSONS.md) — reguły i lekcje.
- [OPIS PROJEKTU](🅐_OPIS/OPIS_PROJEKTU.md), [ROADMAP](🅑_ROADMAP/ROADMAP.md) i [CONSTITUTION](CONSTITUTION.md) — cel, etapy i wartości.
- `🅓_SYSTEM/SKILL/` — procedury na żądanie. `🅔_STRATEGIA/PROOFS/` — dowody. `🅕_PRODUKT/` — kod. `🅖_ARCHIVE/` — historia.
