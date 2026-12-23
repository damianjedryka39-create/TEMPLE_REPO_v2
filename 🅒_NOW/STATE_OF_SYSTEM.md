# STATE — Temple

## TOP-3 BLOCKERS

- Brak znanych blokerów startu na wspieranym środowisku POSIX z Git i Pythonem 3.

## FAKTY

- Bootstrap generuje samodzielne repozytorium i aktywuje walidację kart w pre-commit.
- Stan sesji należy do lokalnego worktree.
- Stare archiwa, dowody i klony repozytoriów są wyłącznie w historii Git (do `a15aec7`).
- `pakiet.py` buduje `dist/Temple.zip` dla innych osób. Dowód: 6 testów, w tym utworzenie projektu z paczki dla innego właściciela (2026-12-23).
