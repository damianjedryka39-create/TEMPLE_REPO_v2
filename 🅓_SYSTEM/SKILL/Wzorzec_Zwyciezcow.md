---
name: Wzorzec_Zwyciezcow
trigger: "wzorzec zwycięzców|wzorzec zwyciezcow|dlaczego to działa|rozbierz to|zrób z tego system|zrób z tego skill|to robię co tydzień|znowu ręcznie|3. raz to samo"
purpose: Zamienia wyniki przyjęte przez Fi (SZTOS / wyśmienicie / KOZAK) oraz powtarzaną ręczną pracę w trwałą regułę, skill albo automat, żeby następny agent zaczynał od zwycięskiego wzoru, nie od zera.
output: Plik `WZORZEC: <temat>` jako sekcja w istniejącym skillu (domyślnie) albo nowy skill / hak / skrypt + 1 linia w CO_PILOT §4 + raport 3 zdania.
agents: [Claude]
cross_link: [Create_Skill.md, Reflect.md, Grill_Me.md]
ecosystem: {{NAZWA_PROJEKTU}}
---

# WZORZEC ZWYCIĘZCÓW — z udanych wyników robi system

## CEL
Nie streszczać sukcesów. Rozebrać je wstecz: co mają WSPÓLNEGO, czego nie widać na pierwszy rzut oka, i zapisać to tak, żeby każdy kolejny agent odtworzył efekt bez zgadywania. Drugi tor: czynność robiona ręcznie ≥3 razy → automat.

## KIEDY UŻYWAĆ
**Fi sam:**
- „wzorzec zwycięzców” + wskazanie 2–3 udanych rzeczy (makiety, prompty, teksty, karty),
- „to robię co tydzień ręcznie: …” → tor B.

**Agent sam (bez pytania):**
- Fi po raz 3. przyjmuje wynik tego samego typu słowem uznania (SZTOS, wyśmienicie, KOZAK, „o to chodziło”) — a wzór nie jest jeszcze zapisany w żadnym skillu,
- agent widzi, że w tej lub poprzednich sesjach (CHECKLIST, karty zadań, PROOFS) ta sama ręczna sekwencja kroków powtórzyła się ≥3 razy,
- przy Reflect / sync_state, gdy sesja zawierała przyjęty wynik.

**Nie używać:** do jednego sukcesu (1 przypadek = anegdota, nie wzór), do odrzuconych wyników (to robi Reflect), do designu w trakcie iteracji (najpierw akceptacja).

## PROCEDURA

### Tor A — wzorzec z sukcesów
1. **Zbierz 3 przypadki przyjęte przez Fi.** Dokładne pliki / prompty / linki + jego słowa akceptacji. Brak 3 → zbierz 2 + napisz „wzór wstępny, CONF ≤0.6”.
2. **Rozbierz każdy osobno** (tabela, nie proza): struktura (kolejność, proporcje, liczby), haczyk (co łapie uwagę w 1 s), elementy niewidoczne (czego NIE ma, co zostało wycięte, ograniczenia), kontekst (o co prosił Fi, co poprawiał po drodze).
3. **Wyciągnij część wspólną** — tylko to, co jest we WSZYSTKICH 3. Reszta = cecha przypadku, nie wzoru.
4. **Kontrprzykład:** znajdź 1 wynik odrzucony („wrrr”, cofnięty) z tej samej dziedziny. Wzór MUSI tłumaczyć, czemu tamten przegrał. Nie tłumaczy → wzór jest za ogólny, wróć do 3.
5. **Test na 4. przypadku:** zastosuj wzór do bieżącego lub następnego zadania tego typu i pokaż wynik Fi. Dopiero jego akceptacja = wzór potwierdzony.
6. **Zapisz** (decyzja wg Create_Skill: update > new):
   - istnieje skill tej dziedziny → dopisz sekcję `## WZORZEC: <temat> (<data>)`: 3–7 reguł + odnośniki do 3 przypadków + kontrprzykład,
   - brak skilla i wzór ma własny trigger → nowy skill przez Create_Skill,
   - wzór to zakaz/kolejność, którą agenci łamią → hak w `.claude/settings.json`.

### Tor B — z ręcznej rutyny automat
1. **Rozpisz proces na kroki** (numerowana lista, kto/co/gdzie, ile minut).
2. **Każdy krok oznacz:** AUTO-DZIŚ (skrypt/hak/cron/skill), AUTO-PÓŹNIEJ (brak dostępu/narzędzia — nazwij czego brakuje), CZŁOWIEK (decyzja smaku Fi — zostaje jego).
3. **Zbuduj automat dla AUTO-DZIŚ**.
4. **Przećwicz awarie przed „gotowe”** (restart serwera, padnięte API, logi poza /tmp).
5. **Szablon 10 minut:** co zostaje Fi = 1 komenda albo 1 kliknięcie + decyzje CZŁOWIEK. Zapisz w skillu dziedziny lub w CHECKLIST.

## ANTY-WZORCE
- Streszczenie zamiast rozbioru („wszystkie są ładne i spójne”) = porażka.
- Wzór z 1 przypadku podany jako pewnik.
- Nowy plik, gdy wystarczy sekcja w istniejącym skillu.
- Przepisywanie sprawdzonego promptu „na lepsze” — wzór OPISUJE, nie zmienia zaakceptowanego tekstu (reguła „słowo w słowo”).
- Automatyzowanie kroku CZŁOWIEK (smak, wybór wariantu, decyzja Fi).
- „Działa” bez przećwiczonej awarii.

## ✅ DONE
- Tor A: tabela 3 przypadków + część wspólna + kontrprzykład wyjaśniony + zapis w skillu (plik:sekcja) + 1 linia w CO_PILOT §4, jeśli nowy skill. Status: WSTĘPNY (przed testem 4.) / POTWIERDZONY (po akceptacji Fi).
- Tor B: lista kroków z oznaczeniem AUTO/CZŁOWIEK + działający automat z dowodem (log/test awarii) + instrukcja „10 minut”.
- Raport do Fi: 3 zdania po ludzku — co odkryłem, gdzie to zapisałem, co od teraz dzieje się samo.
