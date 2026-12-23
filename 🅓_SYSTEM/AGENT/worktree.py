#!/usr/bin/env python3
"""Local worktree inventory, task branches and session leases on POSIX."""
import argparse
from contextlib import contextmanager
import fcntl
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[2]
LEASE_SECONDS = 15 * 60


def git(root, *args, optional=False):
    result = subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, timeout=30
    )
    if result.returncode:
        if optional and result.returncode == 1:
            return None
        raise ValueError(result.stderr.decode(errors="replace").strip() or "odczyt Git nie powiódł się")
    return result.stdout


def worktrees():
    data = git(ROOT, "worktree", "list", "--porcelain", "-z")
    return [
        Path(os.fsdecode(field.removeprefix(b"worktree ")))
        for field in data.split(b"\0") if field.startswith(b"worktree ")
    ]


def snapshot():
    branch = git(ROOT, "symbolic-ref", "--quiet", "--short", "HEAD", optional=True)
    head = git(ROOT, "rev-parse", "--short", "HEAD").decode().strip()
    dirty = bool(git(ROOT, "status", "--porcelain=v1", "-z", "--untracked-files=normal"))
    return (branch.decode().strip() if branch else None), head, dirty


def report(branch, head, dirty):
    refs = git(ROOT, "for-each-ref", "--format=%(upstream:short) %(upstream:track)",
               f"refs/heads/{branch}").decode().strip() if branch else ""
    print(f"WORKTREE: {ROOT} | {branch or 'detached HEAD'} @ {head} | {'zmiany' if dirty else 'czysty'}")
    print(f"UPSTREAM LOKALNY: {refs or 'brak'} | stan Git, bez połączenia z serwerem")
    for tree in worktrees():
        if tree != ROOT:
            print(f"INNY WORKTREE: {tree}{' (niedostępny)' if not tree.is_dir() else ''}")


@contextmanager
def lease_lock(directory):
    directory.mkdir(parents=True, exist_ok=True)
    with (directory / "lease.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        yield


def session_id():
    # Claude Code i Codex uruchamiają każde polecenie w nowej powłoce, więc sam SID
    # nie rozpoznaje własnej dzierżawy. Identyfikator rozmowy jest stały.
    for name in ("WORKFRAME_SESSION_ID", "CLAUDE_CODE_SESSION_ID", "CODEX_THREAD_ID"):
        if os.environ.get(name):
            return os.environ[name]
    return f"posix-{os.getsid(0)}"


def session(command, recover, branch, head, dirty):
    directory = ROOT / ".claude/workframe"
    marker = directory / "session.json"
    owner = session_id()
    with lease_lock(directory):
        previous = json.loads(marker.read_text(encoding="utf-8")) if marker.exists() else None
        if previous is not None and (
            not isinstance(previous, dict) or not isinstance(previous.get("owner"), str)
            or not isinstance(previous.get("contact"), (int, float))
        ):
            raise ValueError(f"nieprawidłowy plik sesji {marker}")
        own = previous is not None and previous["owner"] == owner
        if command in {"checkpoint", "end"} and not own:
            print("STAN PRACY: BLOCKED — polecenie dostępne tylko dla właściciela sesji")
            return 3
        if previous and not own and time.time() - previous["contact"] < LEASE_SECONDS:
            print(f"STAN PRACY: BLOCKED — zajęty przez {previous['owner']}. Uruchom własne worktree.")
            return 3
        if command == "start" and not own and (previous or dirty) and not recover:
            print("STAN PRACY: RECOVERY REQUIRED — sprawdź zachowaną pracę, potem użyj start --recover")
            return 4
        if not branch:
            print("STAN PRACY: BLOCKED — przejdź na gałąź przed kontynuacją")
            return 3
        if command == "end":
            if dirty:
                print("STAN PRACY: RECOVERY REQUIRED — zapisz stan zmian przed zamknięciem sesji")
                return 4
            marker.unlink()
            print("SESJA: CLOSED")
            return 0
        record = {"owner": owner, "contact": time.time(), "branch": branch, "head": head}
        destination = marker.with_suffix(".tmp")
        destination.write_text(json.dumps(record) + "\n", encoding="utf-8")
        destination.replace(marker)
        print(f"STAN PRACY: READY | sesja {owner}")
        return 0


def changed_paths(root, base):
    committed = git(root, "diff", "--no-renames", "--name-only", "-z", f"{base}...HEAD", "--")
    tracked = git(root, "diff", "--no-renames", "--name-only", "-z", "HEAD", "--")
    untracked = git(root, "ls-files", "--others", "--exclude-standard", "-z")
    return set(filter(None, (committed + tracked + untracked).split(b"\0")))


def overlap(base):
    ref = git(ROOT, "rev-parse", "--verify", f"refs/heads/{base}^{{commit}}").decode().strip()
    ours = changed_paths(ROOT, ref)
    conflicts = False
    for tree in worktrees():
        if tree == ROOT:
            continue
        if not tree.is_dir():
            raise ValueError(f"brak dostępu do worktree {tree}")
        shared = sorted(ours & changed_paths(tree, ref))
        if shared:
            conflicts = True
            print(f"WSPÓLNE ŚCIEŻKI Z {tree}:")
            for path in shared:
                print(f"  {os.fsdecode(path)!r}")
    if not conflicts:
        print("WSPÓLNE ŚCIEŻKI: brak w dostępnym pomiarze Git")
    return 5 if conflicts else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("start").add_argument("--recover", action="store_true")
    for name in ("status", "checkpoint", "end"):
        commands.add_parser(name)
    new = commands.add_parser("new")
    new.add_argument("slug")
    new.add_argument("--base", default="main")
    commands.add_parser("overlap").add_argument("--base", default="main")
    args = parser.parse_args()
    try:
        if Path(os.fsdecode(git(ROOT, "rev-parse", "--show-toplevel").rstrip(b"\n"))) != ROOT:
            raise ValueError("skrypt musi leżeć w katalogu własnego projektu Git")
        if args.command == "new":
            if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", args.slug):
                raise ValueError("nazwa worktree musi być w kebab-case")
            main_root = worktrees()[0]
            ref = git(ROOT, "rev-parse", "--verify", f"refs/heads/{args.base}^{{commit}}").decode().strip()
            branch = f"praca-{args.slug}"
            target = main_root / ".claude/worktrees" / branch
            git(main_root, "worktree", "add", "-b", branch, str(target), ref)
            print(target)
            return 0
        if args.command == "overlap":
            return overlap(args.base)
        branch, head, dirty = snapshot()
        if args.command in {"start", "status", "end"}:
            report(branch, head, dirty)
        if args.command == "status":
            return 0
        return session(args.command, getattr(args, "recover", False), branch, head, dirty)
    except BlockingIOError:
        print("STAN PRACY: BLOCKED — aktualizacja dzierżawy w toku, powtórz odczyt", file=sys.stderr)
        return 3
    except (OSError, ValueError, subprocess.TimeoutExpired) as error:
        print(f"STAN PRACY: BLOCKED — {error}", file=sys.stderr)
        return 3


if __name__ == "__main__":
    sys.exit(main())
