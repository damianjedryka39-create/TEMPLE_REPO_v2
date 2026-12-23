---
name: Create_Skill
trigger: "nowy skill|stwórz skill|dodaj skill|zapisz procedurę"
purpose: Zapisuje sprawdzoną procedurę jako skill projektu
output: Plik w 🅓_SYSTEM/SKILL/ i wiersz w tabeli CO_PILOT §4
agents: [Claude]
cross_link: [Wzorzec_Zwyciezcow.md, Workflow_Edit.md]
ecosystem: {{NAZWA_PROJEKTU}}
---

# CREATE_SKILL

1. Sprawdź tabelę w CO_PILOT §4. Gdy istnieje skill tej dziedziny, dopisz do niego sekcję.
2. Nowy plik twórz z `_TEMPLATE_SKILL.md`. Ma mieć jasny trigger, kroki, wynik i warunek zakończenia. Usuń wszystkie pola `{{...}}`.
3. Zapisuj to, co zadziałało i zostało przyjęte przez Fi. Domysły zostaw poza skillem.
4. Dodaj wiersz w CO_PILOT §4. Skill bez wiersza w tabeli jest niewidoczny.
5. Wypróbuj go na prawdziwym zadaniu i popraw to, co było niejasne.

Skill potrzebny we wszystkich projektach na tym komputerze twórz globalnie przez zainstalowany `skill-creator`.
