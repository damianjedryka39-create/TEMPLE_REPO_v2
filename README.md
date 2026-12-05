# Temple v2

Szablon projektu Fi oparty na workframe FiAIOS. Zawiera krótki start sesji, osobne karty zadań, handoff i pracę równoległą w Git worktree.

Nowy projekt z dowolnego katalogu (Git i Python 3, środowisko POSIX):

```bash
python3 /ścieżka/do/TEMPLE_REPO_v2/new_project.py ./Moja-Aplikacja --alias moja-aplikacja --name "Moja aplikacja"
cd ./Moja-Aplikacja
bash '🅓_SYSTEM/AGENT/project_start.sh'
```

[INIT.md](INIT.md) opisuje start od pustego katalogu po pierwszy commit. [AGENTS.md](AGENTS.md) opisuje start sesji i wskazuje procedurę pracy równoległej.

Test szablonu: `python3 -m unittest discover -s tests -v`.
