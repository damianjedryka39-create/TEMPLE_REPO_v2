#!/usr/bin/env python3
"""Create a standalone Temple workframe and its first validated Git commit."""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
AGENT = "🅓_SYSTEM/AGENT"
SKILLS = "🅓_SYSTEM/SKILL"
SHARED = (
    ".gitignore", ".githooks/pre-commit", ".claude/settings.json",
    ".claude/hooks/block-secrets.sh", ".claude/hooks/block-destructive.sh",
    ".claude/hooks/block-git-add-all.sh", "AGENTS.md",
    "LESSONS.md", "_TEMPLATE_SKILL.md",
    f"{AGENT}/CO_PILOT.md", f"{AGENT}/context_view.py", f"{AGENT}/project_start.sh",
    f"{AGENT}/task_guard.py", f"{AGENT}/worktree.py",
    "🅓_SYSTEM/AVATAR/Muaddib.md", "🅓_SYSTEM/WORKFLOW/WORKFLOW.md",
    "🅓_SYSTEM/SOUL/VOICE.md",
    "🅔_STRATEGIA/PROOFS/.gitkeep", "🅕_PRODUKT/.gitkeep", "🅖_ARCHIVE/.gitkeep",
    *(f"{SKILLS}/{name}.md" for name in (
        "Brain_Storming", "Check_Me", "Create_Skill", "Expert_Council", "Grill_Me",
        "Preflight", "Reflect", "Refresh_Repo", "System_Architect", "Workflow_Edit",
        "Wzorzec_Zwyciezcow",
    )),
)
STARTER = (
    "README.md", "CONSTITUTION.md", "🅐_OPIS/OPIS_PROJEKTU.md", "🅑_ROADMAP/ROADMAP.md",
    "🅑_ROADMAP/TASKS/TASK-0001.md", "🅒_NOW/CHECKLIST.md",
    "🅒_NOW/STATE_OF_SYSTEM.md", "🅒_NOW/DECISIONS.md",
    "🅒_NOW/HANDOFF.md",
)
AVATAR = "🅓_SYSTEM/AVATAR/Muaddib.md"
AVATAR_PROJECT = "- **Projekt:** Temple — szablon nowych projektów."
MARKER = re.compile(r"\{\{([A-Z_]+)\}\}")
LESSON_HEADER = "# LESSONS — lekcje projektu\n\n"
SUBSTITUTIONS = re.compile(
    r"\{\{(NAME|DESCRIPTION|DATE|NAZWA_PROJEKTU|OWNER)\}\}"
)


def personalize(text, owner):
    """Wspólne pliki mówią o Fi; w projekcie innej osoby wstaw jej imię."""
    if owner == "Fi":
        return text
    text = re.sub(r"\bFi\b", lambda _: owner, text)
    return re.sub(r"\bFI\b", lambda _: owner.upper(), text)


def iron_rules(content):
    sys.path.insert(0, str(ROOT / AGENT))
    from context_view import section
    content = LESSON_HEADER + section(content, r"⚡ ŻELAZNE.*")
    content = re.sub(r"(?m)^(## ⚡ ŻELAZNE).*", r"\1", content, count=1)
    content = re.sub(r" → L\d+(?: \+ L\d+)?", "", content)
    return content.replace(" Pełny kontekst → odpowiednie L# niżej.", "")


def render(text, values):
    return SUBSTITUTIONS.sub(lambda match: values[match.group(1)], text)


def git(root, *args):
    subprocess.run(["git", "-C", str(root), *args], check=True)


def populate(destination, alias, name, description, owner):
    values = {"NAME": name, "NAZWA_PROJEKTU": name, "DESCRIPTION": description,
              "OWNER": owner, "DATE": datetime.now(timezone.utc).date().isoformat()}
    for path in (*SHARED, *STARTER):
        source = (ROOT / "starter" if path in STARTER else ROOT) / path
        if not source.is_file() or source.resolve() != source:
            raise ValueError(f"brak zwykłego pliku szablonu: {source}")
        target = destination / path
        target.parent.mkdir(parents=True, exist_ok=True)
        if source.suffix != ".md":
            shutil.copy2(source, target)
            if source.suffix == ".sh":
                target.write_text(personalize(source.read_text(encoding="utf-8"), owner), encoding="utf-8")
            continue
        content = personalize(source.read_text(encoding="utf-8"), owner)
        if path == "AGENTS.md":
            content = content.replace("# AGENTS — TEMPLE\n", f"# AGENTS — {name}\n", 1)
            content = content.replace("Alias: `temple`.", f"Alias: `{alias}`.", 1)
        elif path == AVATAR:
            if content.count(AVATAR_PROJECT) != 1:
                raise ValueError(f"brak wiersza projektu w {path}")
            content = content.replace(AVATAR_PROJECT, f"- **Projekt:** {name} — {description}")
        elif path == "LESSONS.md":
            content = iron_rules(content)
        if content.startswith("---\n"):
            content = content.replace("ecosystem: {{NAZWA_PROJEKTU}}",
                                      f"ecosystem: {json.dumps(name, ensure_ascii=False)}", 1)
        target.write_text(render(content, values), encoding="utf-8")
    (destination / ".githooks/pre-commit").chmod(0o755)
    git(destination, "init", "--initial-branch=main", "--template=")
    git(destination, "config", "--local", "core.hooksPath", ".githooks")
    git(destination, "add", "--", *SHARED, *STARTER)
    git(destination, "commit", "-m", "Initialize Temple workframe")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    parser.add_argument("--alias", required=True, help="krótka nazwa w kebab-case")
    parser.add_argument("--name", required=True, help="pełna nazwa")
    parser.add_argument("--description", default="Opisz cel projektu w pierwszym zadaniu.")
    parser.add_argument("--owner", default="Fi")
    args = parser.parse_args()
    target = args.destination.absolute()
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", args.alias):
        parser.error("--alias musi być w kebab-case")
    for value in (args.name, args.description, args.owner):
        if not value.strip() or len(value.splitlines()) != 1 or MARKER.search(value):
            parser.error("nazwa, opis i właściciel muszą być pojedynczą, niepustą linią")
    # Imię trafia też do komunikatów w hookach Bash, więc bez znaków powłoki.
    if not re.fullmatch(r"\w[\w .'-]*", args.owner):
        parser.error("--owner może zawierać litery, cyfry, spację, kropkę, myślnik i apostrof")
    try:
        if target.exists() or target.is_symlink():
            raise ValueError(f"katalog docelowy już istnieje: {target}")
        with tempfile.TemporaryDirectory(prefix=".temple-", dir=target.parent) as temp:
            build = Path(temp) / "project"
            build.mkdir()
            populate(build, args.alias, args.name, args.description, args.owner)
            target.mkdir()
            try:
                build.rename(target)
            except OSError:
                target.rmdir()
                raise
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        print(f"BOOTSTRAP: BLOCKED — {error}", file=sys.stderr)
        return 2
    print(f"PROJECT READY: {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
