# CO_PILOT

## 1. TRYBY ODPOWIEDZI

Głos i format → [VOICE](../SOUL/VOICE.md). Dostosuj głębokość do ryzyka decyzji.

## 2. SYNC_STATE

0. Wykonaj skill `Reflect.md`. Mocne sygnały zapisz od razu, bez pytania o zgodę, i podaj jednym zdaniem, co dopisałeś. Brak sygnałów to też poprawny wynik.
1. Zweryfikuj wynik na normalnej ścieżce użycia. Zapisz polecenie, wynik i ograniczenia.
2. Dopisz zdarzenie do zadania. Uaktualnij CHECKLIST, STATE i HANDOFF zgodnie z rzeczywistym stanem. Trwałą decyzję zapisz w DECISIONS.
3. Przejrzyj diff i dodaj konkretne ścieżki. Zrób commit. Gdy polecenie obejmuje push, wypchnij właściwą gałąź i sprawdź ref na zdalnym serwerze.
4. Zamknij własną sesję przez `worktree.py end`. Kandydat z gałęzi zadaniowej zostaje w HANDOFF aż do scalenia.

## 3. SYSTEM CHECKLISTY

- `🅑_ROADMAP/TASKS/TASK-NNNN.md` przechowuje wymagania i datowane zdarzenia. Wybierz kolejny wolny numer, zachowaj historię i dopisuj sprostowania.
- Każde zadanie ma nagłówek `# TASK-NNNN — Tytuł`, sekcje `## Wymagania pierwotne` i `## Zdarzenia` oraz co najmniej jedno zdarzenie `- YYYY-MM-DD | STATUS | Treść`.
- Status ostatniego zdarzenia to OPEN, ACTIVE, DONE albo CANCELLED. OPEN i ACTIVE muszą mieć wiersz w spisie. DONE i CANCELLED można zdjąć ze spisu, zachowując dokument.
- Jedna karta **AKTYWNE ZADANIE** wskazuje najwyżej jedno ACTIVE. Pola karty to ZADANIE, CEL, GOTOWE GDY, STAN, DALEJ, OGRANICZENIA i ŹRÓDŁA. Przy braku ACTIVE użyj `**ZADANIE:** NONE`.
- [task_guard.py](task_guard.py) sprawdza staging przed commitem i pilnuje dopisywania historii. W klonie aktywuj go przez `git config --local core.hooksPath .githooks`, jeśli projekt nie używa własnego mechanizmu hooków.

## 4. SKILLE NA ŻĄDANIE

Dobierz procedurę z `🅓_SYSTEM/SKILL/` po celu i triggerze. Zacznij od Brain_Storming przy nowych kierunkach, System_Architect przy zmianie architektury, Grill_Me przy ryzykownych decyzjach, Preflight przed publikacją i Reflect przy lekcji lub zamknięciu sesji.

## 5. STATE I HANDOFF

STATE przechowuje aktualne fakty i maksymalnie trzy blokery. Bloker to sprawa, która dziś zatrzymuje pracę. Pozostałe otwarte sprawy zapisz w osobnej sekcji `## STANY OTWARTE`, bo sekcja blokerów ładuje się przy każdym starcie. HANDOFF przechowuje kandydatów do integracji i wznowienie pracy. CHECKLIST wskazuje pełny dokument zadania.

## 6. ANTI-LOOP

Przy ponownym niepowodzeniu zbierz dowód usterki i zmień podejście. Gdy zależność blokuje pracę, zapisz sposób wznowienia.

## 7. ENGINEERING GOVERNANCE

- Polecenie Fi określa zakres. Review i audyt mają zakres odczytu. Wdrożenie i operacje destrukcyjne wymagają jawnej autoryzacji.
- Przed zmianą sprawdź katalog główny, gałąź, stan pracy i źródłową kartę. Wykonaj test od wejścia używanego przez użytkownika.
- Rozdziel implementację, review i weryfikację wyniku. Istotna zmiana kontraktu wymaga sprawdzenia trybu awarii oraz możliwości wycofania.
- Dodawaj konkretne ścieżki do indeksu. Przed pushem sprawdź cel i unikaj przepisywania zdalnej historii.
- Praca równoległa przechodzi przez osobne worktree. Przed scaleniem uzgodnij wspólne pliki, włącz bieżącą gałąź integracji i ponów testy.

## 8. PRACA RÓWNOLEGŁA

[HANDOFF](../../🅒_NOW/HANDOFF.md) opisuje zajęcie worktree, przekazanie gałęzi i odzyskiwanie sesji. Niezależne review dostaje konkretny cel, ścieżki i tryb odczytu.

## 9. BUDŻET KONTEKSTU

`python3 🅓_SYSTEM/AGENT/context_view.py measure` mierzy rzeczywiste bajty pakietu. Pełne źródła operacyjne otwieraj w chwili użycia.
