# INIT — utworzenie projektu

Potrzebujesz Git z obsługą `worktree list --porcelain -z`, Python 3.9+, Bash i terminala POSIX. Pierwszy commit używa tożsamości ustawionej w Git.

## 1. Utwórz projekt

```bash
python3 /ścieżka/do/TEMPLE_REPO_v2/new_project.py ./Moja-Aplikacja \
  --alias moja-aplikacja --name "Moja aplikacja" \
  --description "Co i dla kogo budujemy"
```

Folder nadrzędny musi istnieć. Generator tworzy nowy katalog, inicjuje `main`, włącza pre-commit i zapisuje pierwszy commit. `--description` i `--owner` są opcjonalne. Repozytorium startuje z kartą `TASK-0001`. Zdalny Git konfigurujesz osobno dla tego projektu.

## 2. Zacznij pracę

```bash
cd ./Moja-Aplikacja
bash '🅓_SYSTEM/AGENT/project_start.sh'
```

Karta w `🅑_ROADMAP/TASKS/TASK-0001.md` prowadzi przez określenie pierwszego zakresu. Przy następnym klonie skonfiguruj lokalny pre-commit zgodnie z CO_PILOT §3. W worktree wspólna konfiguracja Git działa automatycznie.

Alias jest zapisany w AGENTS.md. Aby używać skrótu `rehydrate <alias>` z katalogu nadrzędnego GOFANS, dodaj ręcznie dokładną ścieżkę projektu i delegację do jego lokalnego kontraktu w routerze workspace. Bezpośredni start działa również poza GOFANS.

## Utrzymanie szablonu

Lista przenośnych plików jest w `new_project.py`. Dane początkowe są w `starter/`. Do projektu trafiają wspólne reguły i wybrane skille. Decyzje Temple, materiał badawczy, klony w `REPOSITORIES/`, archiwa i lokalny stan sesji zostają w repozytorium szablonu.
