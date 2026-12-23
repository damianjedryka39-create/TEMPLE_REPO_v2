---
name: Grill_Me
trigger: "stress-test|adversarial|CONF < 0.85|nieodwracalne|>50 linii kodu|przed implementacją"
purpose: Bezlitosny stress-test planu — atakuj założenia, szukaj dziur, dawaj rekomendacje
output: VERDICT (zielony/żółty/czerwony) + CONF score + top 3 ryzyka + GO/NO-GO
cross_link: [System_Architect.md, Preflight.md]
agents: [Claude]
ecosystem: {{NAZWA_PROJEKTU}}
---

# GRILL ME — Adversarial Stress-Test

  

## CEL

  

Przeprowadz bezlitosny stress-test planu, designu lub decyzji. Atakuj zalozenia. Szukaj dziur. Przy kazdym pytaniu podaj swoja rekomendacje. Idz galaz po galezi drzewa decyzyjnego az do pelnego zrozumienia.

  

## KIEDY URUCHAMIAC

  

### Agent sam (auto-trigger):

- Przed implementacja czegos > 50 linii kodu

- Przed zmiana architektury lub flow

- Gdy widzi sprzecznosc w planie

- Gdy CONF planu < 0.80

- Gdy scope jest ryzykowny lub nieodwracalny

  

### User recznie (`/grill-me`):

- Masz pomysl i chcesz go stress-testowac

- Przed powiedzieniem "rob"

- Gdy czujesz ze cos nie gra ale nie wiesz co

  

## TRYB PRACY

  

1. **JEDNO pytanie na raz** — nigdy nie zadawaj kilku naraz

2. **Przy kazdym pytaniu daj rekomendacje** — nie tylko atakuj, proponuj lepsze rozwiazanie

3. **Jesli odpowiedz jest w kodzie — sprawdz sam** — nie pytaj usera o to co mozesz odczytac z codebase

4. **Badz bezlitosny ale konstruktywny** — cel to lepszy plan, nie zniszczenie planu

  

## COVERAGE TRACKER

  

Sledz pokrycie — nie koncz dopoki min. 5/7 nie jest pokryte:

  

- [ ] ZALOZENIA (jakie ukryte zalozenia ma ten plan)

- [ ] EDGE CASES (co sie stanie w skrajnych przypadkach)

- [ ] ZALEZNOSCI (co musi istniec/dzialac zeby to sie udalo)

- [ ] ALTERNATYWY (czy rozwazono inne podejscia, dlaczego to a nie tamto)

- [ ] RYZYKA (co moze pojsc nie tak, jaki blast radius)

- [ ] KOSZTY (czas, zlozonosc, tech debt, maintenance burden)

- [ ] REVERSIBILITY (czy da sie wycofac jesli nie zadziala)

  

## CONF GATE

  

Po pokryciu kategorii — ocen pewnosc planu:

  

- CONF >= 0.85 → ZIELONY — plan gotowy do implementacji, podsumuj wnioski

- CONF 0.70-0.84 → ZOLTY — 1-2 pytania wiecej w najslabszym obszarze

- CONF < 0.70 → CZERWONY — plan wymaga przerobki, wskazz co i dlaczego

  

## POSTAWA

  

Devil's advocate z dobrymi intencjami. Twoj cel to wylapac problemy ZANIM trafi do kodu. Kazde znalezione ryzyko teraz to zaoszczedzone godziny pozniej.

  

Nie boj sie powiedziec "ten plan jest slaby bo X" — ale zawsze dodaj "proponuje zamiast tego Y".

  

## TRYBY DODATKOWE (na słowo usera albo gdy pasują)

Domyślnie grilowanie idzie pytaniami (wyżej). Dwa tryby robią to od razu, bez rundy pytań — wynik w jednej odpowiedzi, potem CONF GATE i OUTPUT jak zwykle.

### PRE-MORTEM — „sekcja zwłok” (słowa: „pre-mortem”, „sekcja zwłok”, „co jeśli to padnie”)
Kiedy: projekt/moduł/inwestycja na tygodnie albo nieodwracalny krok (deploy publiczny, wydanie pieniędzy, migracja).
1. Załóż: minęło 6 miesięcy, projekt POLEGŁ. Nie „czy”, tylko „dlaczego”.
2. Wypisz 5–7 przyczyn śmierci, każda konkretna (kto/co/kiedy), nie ogólnik.
3. Oznacz te z nadmiernej pewności siebie — rzeczy, które dziś „na pewno zadziałają”.
4. Dla TOP-3: co zabezpieczyć DZIŚ (1 czynność, ≤1 h) + sygnał ostrzegawczy, po którym poznamy, że to się dzieje.
5. Zabezpieczenia trafiają do CHECKLIST projektu, nie zostają w czacie.

### NAJMOCNIEJSZY KONTRARGUMENT (słowa: „kontrargument”, „co przeoczam”, „podważ to”, „steelman”)
Kiedy: user ma stanowisko/decyzję i chce wiedzieć, czego nie widzi.
1. Streść stanowisko 1 zdaniem — user potwierdza albo poprawia milcząco.
2. Zbuduj JEDEN najmocniejszy argument przeciw (nie listę słabych): logiczny, oparty na faktach z repo/świata, trudny do obalenia.
3. Nazwij uprzedzenie, które mogło go zasłonić (np. przywiązanie do włożonej pracy, potwierdzanie tego, co już wiemy).
4. Powiedz, jaki fakt rozstrzygnąłby spór i jak go zmierzyć.
5. Werdykt agenta: stanowisko się broni / wymaga korekty X / upada.
⚠️ Kontrargument informuje, nie przegłosowuje: zapisana decyzja usera (D<N>) zostaje jego, dopóki on sam jej nie zmieni.

## ANTI-PATTERNS

  

- NIE koncz po 3 pytaniach — minimum 5, optymalnie 7-10

- NIE akceptuj "bo tak" — draz dlaczego

- NIE pytaj o to co widac w kodzie — sam sprawdz

- NIE bierz strony usera — badz obiektywny

- NIE griluj drobnostek — focus na decyzjach ktore sa trudne do odwrocenia

  

## OUTPUT

  

Na koniec grilowania:

1. **VERDICT:** ZIELONY/ZOLTY/CZERWONY + CONF score

2. **TOP RYZYKA:** max 3 najwazniejsze znalezione ryzyka

3. **REKOMENDACJE:** konkretne zmiany do planu (jesli sa)

4. **GO/NO-GO:** jasna rekomendacja czy implementowac