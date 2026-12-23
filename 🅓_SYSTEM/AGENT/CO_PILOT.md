# CO_PILOT

## 1. TRYBY ODPOWIEDZI

Głos i format → [VOICE](../SOUL/VOICE.md). Dostosuj głębokość do ryzyka decyzji.

## 2. SYNC_STATE

**Po każdym zamkniętym bloku pracy, bez komendy:** zdarzenie w karcie zadania, `STAN` i `DALEJ` w CHECKLIST, `HANDOFF §PUNKT WEJŚCIA`, commit konkretnych ścieżek. Gdy projekt ma zdalne repozytorium, także push.

**Komenda `sync_state` = pełny przegląd.** Robi go agent, nigdy Codex:

0. Wykonaj skill `Reflect.md`. Mocne sygnały zapisz od razu, bez pytania o zgodę, i podaj jednym zdaniem, co dopisałeś. Brak sygnałów to też poprawny wynik.
1. Zweryfikuj wynik na normalnej ścieżce użycia. Zapisz polecenie, wynik i ograniczenia.
2. Dopisz zdarzenie do zadania. Uaktualnij CHECKLIST, STATE i HANDOFF zgodnie z rzeczywistym stanem. Trwałą decyzję zapisz w DECISIONS.
3. Przejrzyj diff i dodaj konkretne ścieżki. Zrób commit. Gdy polecenie obejmuje push, wypchnij właściwą gałąź i sprawdź ref na zdalnym serwerze.
4. **Sprawdź przekazanie:** `python3 🅓_SYSTEM/AGENT/context_view.py core` ma pokazać w karcie prawdziwy następny krok. Niedokończona lub zapowiedziana praca = karta ACTIVE z celem, plikami, krokami i pytaniami do Fi. `NONE` tylko wtedy, gdy naprawdę nic nie czeka. Nie dawaj Fi tekstu do wklejenia.
5. Zamknij własną sesję przez `worktree.py end`. Kandydat z gałęzi zadaniowej zostaje w HANDOFF aż do scalenia.

## 3. SYSTEM CHECKLISTY

- `🅑_ROADMAP/TASKS/TASK-NNNN.md` przechowuje wymagania i datowane zdarzenia. Wybierz kolejny wolny numer, zachowaj historię i dopisuj sprostowania.
- Każde zadanie ma nagłówek `# TASK-NNNN — Tytuł`, sekcje `## Wymagania pierwotne` i `## Zdarzenia` oraz co najmniej jedno zdarzenie `- YYYY-MM-DD | STATUS | Treść`.
- Status ostatniego zdarzenia to OPEN, ACTIVE, DONE albo CANCELLED. OPEN i ACTIVE muszą mieć wiersz w spisie. DONE i CANCELLED można zdjąć ze spisu, zachowując dokument.
- Jedna karta **AKTYWNE ZADANIE** wskazuje najwyżej jedno ACTIVE. Pola karty to ZADANIE, CEL, GOTOWE GDY, STAN, DALEJ, OGRANICZENIA i ŹRÓDŁA. Przy braku ACTIVE użyj `**ZADANIE:** NONE`.
- [task_guard.py](task_guard.py) sprawdza staging przed commitem i pilnuje dopisywania historii. W klonie aktywuj go przez `git config --local core.hooksPath .githooks`, jeśli projekt nie używa własnego mechanizmu hooków.

## 4. SKILLE NA ŻĄDANIE

Dobierz procedurę po celu i przeczytaj cały jej plik przed użyciem. Proste zadanie wykonaj bez skilla. Jedna procedura na operację.

| Skill | Kiedy |
|---|---|
| Check_Me | Niejasny cel, brak danych, wywiad przed dużym projektem |
| Brain_Storming | Nowy kierunek, wiele opcji |
| System_Architect | Architektura, build-vs-buy, refaktor, API |
| Grill_Me | Ryzykowna lub nieodwracalna decyzja; także „pre-mortem” i „kontrargument” |
| Expert_Council | Druga opinia przed dużą decyzją (uruchamia 3 subagentów) |
| Preflight | Przed publikacją i przed DONE |
| Reflect | Korekta od Fi, koniec sesji |
| Wzorzec_Zwyciezcow | Trzeci przyjęty wynik tego samego typu, ręczna rutyna powtarzana co najmniej 3 razy |
| Refresh_Repo | „Odchudź”, zbyt długie pliki stanu |
| Create_Skill | Nowa procedura warta zapisania |
| Workflow_Edit | Zmiana struktury plików, startu lub procedur |

Skille wizualne i do promptów dla GPT mieszkają w `GOFANS_NEOVERSE/🅓_SYSTEM/SKILL/`, a badawcze w `Fi_Ai_Os/🅓_SYSTEM/SKILL/`. Czytaj je stamtąd, gdy zadanie tego wymaga.

## 5. STATE I HANDOFF

STATE przechowuje aktualne fakty i maksymalnie trzy blokery. Bloker to sprawa, która dziś zatrzymuje pracę. Pozostałe otwarte sprawy zapisz w osobnej sekcji `## STANY OTWARTE`, bo sekcja blokerów ładuje się przy każdym starcie. HANDOFF przechowuje kandydatów do integracji i wznowienie pracy. CHECKLIST wskazuje pełny dokument zadania.

| Informacja | Jedyny właściciel |
|---|---|
| Cel, stan i następny ruch | `CHECKLIST §AKTYWNE ZADANIE` |
| Wymagania i historia zadania | `🅑_ROADMAP/TASKS/TASK-NNNN.md` |
| Wejście dla następnego agenta, otwarte decyzje Fi, wycofanie | `HANDOFF §PUNKT WEJŚCIA` |
| Fakty systemu i blokery | STATE |
| Trwałe wybory | DECISIONS |

Limity: STATE 150 linii, DECISIONS 200 linii. Wpis mówi, co jest prawdą dziś, i wskazuje dowód. Nowy fakt zastępuje stary. Nadmiar przenosi skill Refresh_Repo.

## 6. ANTI-LOOP

Druga nieudana próba: zbierz dowód usterki i zmień podejście. Trzecia bez postępu: powiedz Fi, co blokuje i czego potrzebujesz. Gdy zależność blokuje pracę, zapisz sposób wznowienia.

## 7. ENGINEERING GOVERNANCE

- Polecenie Fi określa zakres. Review i audyt mają zakres odczytu. Wdrożenie i operacje destrukcyjne wymagają jawnej autoryzacji.
- Przed zmianą sprawdź katalog główny, gałąź, stan pracy i źródłową kartę. Wykonaj test od wejścia używanego przez użytkownika.
- Rozdziel implementację, review i weryfikację wyniku. Istotna zmiana kontraktu wymaga sprawdzenia trybu awarii oraz możliwości wycofania.
- Dodawaj konkretne ścieżki do indeksu. Przed pushem sprawdź cel i unikaj przepisywania zdalnej historii.
- Praca równoległa przechodzi przez osobne worktree. Przed scaleniem uzgodnij wspólne pliki, włącz bieżącą gałąź integracji i ponów testy.

## 8. PRACA RÓWNOLEGŁA

Główny katalog ma jednego właściciela naraz. Przy `BLOCKED` sam, bez pytania Fi, przejdź do własnego worktree.

- Start: `project_start.sh` ze ścieżki wybranego worktree. Wypisuje pakiet i zajmuje lokalną dzierżawę. Claude Code i Codex są rozpoznawane po identyfikatorze rozmowy. W innym narzędziu ustaw stałe `WORKFRAME_SESSION_ID`.
- `python3 🅓_SYSTEM/AGENT/worktree.py new nazwa-zadania` tworzy kopię z lokalnego `main` (inna baza: `--base nazwa`). Przejdź do wypisanej ścieżki i uruchom start **z tej kopii**.
- `worktree.py checkpoint` odświeża dzierżawę. Jest ważna 15 minut od ostatniego kontaktu.
- `worktree.py status` pokazuje katalogi, gałąź i stan zmian. Upstream pochodzi z ostatniego lokalnego odczytu, więc po publikacji sprawdź ref na serwerze.
- Przy `RECOVERY REQUIRED` obejrzyj `git status` i diff, ustal, co zachować, potem `project_start.sh --recover`.

**Integracja:**
1. Na gałęzi zadaniowej zapisz wynik, testy i następny krok. Kandydata wpisz w tabeli HANDOFF.
2. `worktree.py overlap` pokazuje pliki zmienione też w innych worktree. Wspólne pliki uzgodnij przed scaleniem.
3. Włącz bieżący `main` do gałęzi, ponów testy, scal i uaktualnij tabelę. `worktree.py end` zwalnia dzierżawę przy czystym drzewie, potem `git worktree remove`.

Dzierżawa działa w komendach workframe; edytory i zwykły Git jej nie widzą.

## 9. BUDŻET KONTEKSTU

`python3 🅓_SYSTEM/AGENT/context_view.py measure` mierzy rzeczywiste bajty pakietu. Pełne źródła operacyjne otwieraj w chwili użycia. Najpierw szukaj, potem czytaj potrzebny fragment. Jedna rozmowa = jeden temat. Kontynuację zapisujesz w karcie (§2), a Fi wpisuje tylko `rehydrate <alias>`.

## 10. CODE REVIEW I ILOŚĆ SPRAWDZANIA

- Testy tego, co zmieniłeś, uruchom raz. Pełny zestaw raz, na końcu. Ryzykowna zmiana (migracja, produkcja, harmonogram) dostaje tyle kontroli, ile potrzeba.
- **„code review” na końcu sesji robi Codex, przed `sync_state`.** Zakres: `git diff <SHA startu>..HEAD`. Sesja z samymi dokumentami albo samym wyglądem nie wymaga Codexa.

```bash
codex exec --sandbox read-only --skip-git-repo-check "$(cat prompt.txt)" < /dev/null
```

```text
TASK MODE: INDEPENDENT CODE REVIEW
Do NOT run rehydrate. Do NOT adopt a persona. Do NOT return a status block.
Do NOT explore the repository. Read ONLY these files: <diff i pełne zmienione pliki>
GOAL: correctness.
FORMAT: BLOCK/SHOULD/NIT + file:line + sequence of events. Last line: VERDICT.
```

- Review bezpieczeństwa formułuj obronnie: czy te reguły są egzekwowane.
- Każde znalezisko oceń z dowodem, popraw trafne, uruchom testy. Najwyżej jedna runda kontrolna.
