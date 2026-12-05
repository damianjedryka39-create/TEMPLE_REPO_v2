# HANDOFF — praca, integracja i wznowienie

## Sesja i osobny worktree

- Zacznij od `project_start.sh` w ścieżce wybranego worktree. Skrypt wypisze pakiet i zajmie lokalną dzierżawę.
- Gdy główny katalog jest zajęty, użyj `python3 🅓_SYSTEM/AGENT/worktree.py new nazwa-zadania`. Domyślna baza to lokalny `main`. Dla innej dodaj `--base nazwa`. Przejdź do wypisanej ścieżki i uruchom start **z tej kopii**.
- `worktree.py checkpoint` odświeża dzierżawę. Jeżeli narzędzia uruchamiają każde polecenie w osobnej sesji terminala, podawaj im tę samą, unikalną dla danego agenta wartość `WORKFRAME_SESSION_ID`. Dzierżawa jest ważna 15 minut od ostatniego kontaktu.
- Przy `RECOVERY REQUIRED` obejrzyj `git status`, diff i poprzednie zapisy w tym katalogu. Po uzgodnieniu co zachować wznowisz przez `project_start.sh --recover`. Aktywna dzierżawa innego agenta pozostaje zajęta.
- `worktree.py status` pokazuje katalogi, własną gałąź, stan zmian i lokalny upstream. Przy publikacji sprawdź ref na serwerze. Sam upstream pokazuje stan ostatniego lokalnego odczytu.

## Przekazanie do integracji

1. Na gałęzi zadaniowej zapisz wynik, testy i następny krok. W głównej sesji wpisz kandydata w tabeli poniżej.
2. Przed integracją użyj `worktree.py overlap` z gałęzi zadaniowej. Wynik porównuje zmienione pliki, w tym niezapisane zmiany innych dostępnych worktree. Wspólne pliki oznaczają potrzebę uzgodnienia z właścicielem.
3. Po uzgodnieniu włącz bieżącą gałąź integracji do gałęzi zadaniowej, zweryfikuj zachowanie, scal i uaktualnij tabelę. `worktree.py end` zwalnia własną dzierżawę przy czystym drzewie. Worktree możesz usunąć standardowym `git worktree remove` po weryfikacji scalenia.

Dzierżawa obowiązuje w komendach workframe. Agent stosujący workflow używa jej przed zmianą plików. Zwykłe edytory i polecenia Git działają niezależnie. Pomiar plików pomija rzeczy ignorowane przez Git. Integracja wymaga sprawdzenia konfliktów i testów nawet przy pustej liście wspólnych ścieżek.

## Kandydaci

| Zadanie | Gałąź / commit | Dowód i następny krok |
|---|---|---|
