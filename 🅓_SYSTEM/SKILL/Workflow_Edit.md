---
name: Workflow_Edit
trigger: zmiana struktury workflow, rehydrate, procedur lub odwołań
purpose: Utrzymuje spójność plików i komend po przebudowie workframe
output: Zweryfikowany bootstrap, referencje oraz wpis decyzji
cross_link: [Grill_Me.md, Preflight.md]
---

# Workflow Edit

1. Ustal docelowe pliki, używane ścieżki i wywołania. Sprawdź listę źródeł rehydrate, manifest bootstrapu i ustawienia hooków.
2. Przy migracji przenieś historię do archiwum lub zachowaj kompatybilny odnośnik. Zmień ścieżki w instrukcjach i normalnych punktach wejścia.
3. Uruchom start od docelowej komendy, sprawdź obecność wszystkich źródeł i wyszukaj osierocone odwołania.
4. Gdy projekt jest szablonem, wykonaj bootstrap do świeżego katalogu. Zrób test commita i pracy równoległej. Sprawdź również błędne lub niekompletne wejście.
5. Użyj Grill_Me do podważenia założeń o zależnościach i odwracalności. Zapisz decyzję z dowodem w DECISIONS.
