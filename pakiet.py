#!/usr/bin/env python3
"""Buduje dist/Temple.zip dla innej osoby: generator i wspólne pliki, bez prywatnej historii."""
from pathlib import Path
import re
import zipfile

from new_project import ROOT, SHARED, STARTER, iron_rules

PRIVATE = re.compile(r"(?i)gofans|fi_?ai_?os|damian|radk|radek|/root/|@gmail|skatte|tailscale")
LOCAL_SKILLS = re.compile(r"(?m)^Skille wizualne i do promptów dla GPT mieszkają.*\n")
README = """# Temple — szkielet projektu dla pracy z agentami AI

Tworzy nowy projekt z gotowym startem sesji, kartami zadań, regułami, strażnikami i skillami.
Działa z Claude Code i Codexem.

## Wymagania

Git (z ustawionym `user.name` i `user.email`), Python 3.9+ i Bash. macOS lub Linux; na Windows użyj WSL.
Codex jest opcjonalny: bez niego końcowe code review zleć osobnej rozmowie Claude.

## Nowy projekt

Rozpakuj paczkę, wejdź do folderu `Temple` i uruchom ze swoimi danymi:

```bash
python3 new_project.py ../Moj-Projekt --alias moj-projekt \\
  --name "Mój projekt" --owner "Imię" --description "Co i dla kogo budujemy"
```

## Pierwsza rozmowa

Otwórz folder nowego projektu w Claude Code i napisz:

> Przeczytaj AGENTS.md i wykonaj REHYDRATE. Potem zacznij TASK-0001: przeprowadź ze mną wywiad skillem Check_Me.

Na końcu każdej sesji napisz `sync_state`, a agent zapisze stan pracy.

## Co dostosować

- `VOICE.md`: jak agent ma do Ciebie mówić. Zmienia się też sam po Twoich korektach.
- `Muaddib.md`: imię i rola agenta.
- `CONSTITUTION.md`: zasady, których agent nie może złamać.
"""


def main():
    target = ROOT / "dist/Temple.zip"
    files = {"README.md": README}
    for path in (*SHARED, *(f"starter/{name}" for name in STARTER), "new_project.py"):
        source = ROOT / path
        if not source.is_file() or source.resolve() != source:
            raise SystemExit(f"PAKIET: BLOCKED — brak zwykłego pliku: {source}")
        text = source.read_text(encoding="utf-8")
        if path == "LESSONS.md":
            text = iron_rules(text)
        elif path.endswith("CO_PILOT.md"):
            text, count = LOCAL_SKILLS.subn("", text)
            if count != 1:
                raise SystemExit("PAKIET: BLOCKED — zmienił się wiersz o lokalnych skillach w CO_PILOT")
        elif path == "new_project.py":
            old = 'parser.add_argument("--owner", default="Fi")'
            if text.count(old) != 1:
                raise SystemExit("PAKIET: BLOCKED — zmienił się argument --owner")
            text = text.replace(old, 'parser.add_argument("--owner", required=True, help="imię właściciela")')
        files[path] = text
    leaks = [f"{path}: {m.group()}" for path, text in files.items() for m in PRIVATE.finditer(text)]
    if leaks:
        raise SystemExit("PAKIET: BLOCKED — prywatne treści:\n" + "\n".join(leaks))
    target.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as archive:
        for path, text in files.items():
            archive.writestr(f"Temple/{path}", text)
    print(f"PAKIET: {target} | {len(files)} plików | {target.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
