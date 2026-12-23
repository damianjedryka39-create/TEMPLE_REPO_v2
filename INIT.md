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

## 3. Podłącz projekt do workspace (robi agent)

1. W `/root/GOFANS-NEOVERSE/AGENTS.md` dodaj alias do tabeli projektów.
2. Obok sekcji „Wejście do szablonu Temple” dopisz ten sam wyjątek dla nowego aliasu: odczyt lokalnego `AGENTS.md` i jeden start `project_start.sh`. Bez tego `rehydrate <alias>` zabroni uruchomienia startu.
3. Zdalne repozytorium i pierwszy push wymagają polecenia Fi.

## Paczka dla innej osoby

`python3 pakiet.py` tworzy `dist/Temple.zip`: generator i wspólne pliki, bez historii Git, lekcji i decyzji Fi. Samego repozytorium nie udostępniaj, bo jego historia zawiera prywatne notatki.

## Utrzymanie szablonu

- Lista przenośnych plików jest w `new_project.py`. Dane początkowe są w `starter/`.
- Decyzje, lekcje i historia Temple zostają w repozytorium szablonu. Stare archiwa, dowody i klony usunięto 2026-12-23, są w historii Git (`a15aec7`).
- Aktualizacja: porównaj wspólne pliki z `Fi_Ai_Os` i `GOFANS_NEOVERSE`, przenieś tylko reguły ważne dla każdego projektu, uruchom testy z README.
