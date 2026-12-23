---
name: Refresh_Repo
trigger: "refresh repo|odchudź|archiwizuj wiedzę|za dużo wiedzy|narasta wiedza"
purpose: Odchudza pliki stanu. Stara treść trafia dosłownie do archiwum, w plikach roboczych zostaje skrót z odnośnikiem
output: Krótsze pliki stanu, dosłowne archiwum, commit i raport przed/po
agents: [Claude]
cross_link: [Reflect.md, Workflow_Edit.md]
ecosystem: {{NAZWA_PROJEKTU}}
---

# REFRESH_REPO — wiedza krótka, historia w archiwum

## Kiedy

Fi mówi „odchudź”, plik przekroczył limit z CO_PILOT §5 albo start sesji wyraźnie urósł. Rób to po zamkniętym bloku pracy, nie w środku zadania.

## Zasady

1. **Nic nie ginie.** Najpierw dosłowna kopia do archiwum, potem skrót.
2. Jeden plik archiwum na źródło, dopisywany na końcu: `🅖_ARCHIVE/STATE_HISTORY.md`, `🅖_ARCHIVE/DECISIONS_ARCHIVE.md`, `🅖_ARCHIVE/LESSONS_HISTORY.md`, `🅖_ARCHIVE/HANDOFF_HISTORY.md`.
3. Poza zakresem: `WORKFLOW.md`, `Grill_Me.md`, treść decyzji, karty w `🅑_ROADMAP/TASKS/`, PROOFS i pliki Fi.
4. Numery reguł i decyzji są stałe.
5. Fakt, który nadal opisuje dzisiejszy system, zostaje.

## Kroki

1. **Pomiar przed:** `python3 🅓_SYSTEM/AGENT/context_view.py measure` oraz `wc -c` plików stanu. Licz bajty, bo wpisy rosną wszerz.
2. **Klasyfikacja wpisów:** aktualne → skróć; zamknięte i historia → archiwum; duplikat → odnośnik do właściciela z CO_PILOT §5.
3. **Archiwum:** dopisz całą starą sekcję z datą na końcu właściwego pliku.
4. **Skrót:** co jest prawdą dziś i gdzie jest dowód. Najwyżej 5 zdań na wpis.
5. **Kontrola:** każdy usunięty wiersz jest w archiwum, `context_view.py core` przechodzi, numeracja nie ma dziur.
6. **Zapis:** commit konkretnych ścieżek. Raport: ile było, ile jest, dokąd poszła historia.
