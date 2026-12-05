#!/usr/bin/env python3
"""Protect task records against accidental loss. Default: validate Git INDEX vs HEAD.

This is a local quality gate, not a security boundary against a user disabling hooks.
No writes, services or external dependencies. --worktree is a pre-staging diagnostic.
"""
import argparse
from datetime import date
from pathlib import Path
import re
import subprocess
import sys

from context_view import section, validate_task

ROOT = Path(__file__).resolve().parents[2]
CHECKLIST = "🅒_NOW/CHECKLIST.md"
TASKS = "🅑_ROADMAP/TASKS/"
PATHS = [CHECKLIST, TASKS]
ID = r"TASK-\d{4}"
ROW = re.compile(r"^- \[([ x])\] \[(TASK-\d{4})\]\(\.\./🅑_ROADMAP/TASKS/(TASK-\d{4})\.md\) — (OPEN|ACTIVE|DONE|CANCELLED) — (.+)$")
EVENT = re.compile(r"^- (\d{4}-\d{2}-\d{2}) \| (OPEN|ACTIVE|DONE|CANCELLED) \| (\S.*)$")
TERMINAL = {"DONE", "CANCELLED"}


def git(root, *args):
    result = subprocess.run(["git", "-C", str(root), *args], capture_output=True, check=False)
    if result.returncode:
        raise ValueError(f"git {' '.join(args[:2])} failed: {result.stderr.decode(errors='replace')}")
    return result.stdout


def snapshot(root, kind):
    """Read tracked blobs by object ID, never substitute unstaged working content."""
    if kind == "head":
        head = subprocess.run(["git", "-C", str(root), "rev-parse", "--verify", "--quiet", "HEAD"],
                              stdout=subprocess.DEVNULL, check=False)
        if head.returncode == 1:  # Initial commit.
            return {}
        if head.returncode:
            raise ValueError("cannot read HEAD")
        entries = git(root, "ls-tree", "-rz", "HEAD", "--", *PATHS)
    else:
        entries = git(root, "ls-files", "--stage", "-z", "--", *PATHS)
    result = {}
    for entry in entries.split(b"\0"):
        if not entry:
            continue
        meta, raw_path = entry.split(b"\t", 1)
        mode, middle, last = meta.split()
        oid = last if kind == "head" else middle
        path = raw_path.decode("utf-8")
        if mode not in (b"100644", b"100755") or (kind != "head" and last != b"0"):
            raise ValueError(f"non-regular or unmerged record: {path}")
        if kind == "worktree":
            file = root / path
            if file.is_symlink():
                raise ValueError(f"symlink record: {path}")
            if file.exists():
                result[path] = file.read_bytes()
        else:
            result[path] = git(root, "cat-file", "blob", oid.decode())
    if kind == "worktree":
        checklist = root / CHECKLIST
        if checklist.is_symlink():
            raise ValueError(f"symlink record: {CHECKLIST}")
        if checklist.is_file():
            result[CHECKLIST] = checklist.read_bytes()
        for file in (root / TASKS).glob("*.md"):
            if file.is_symlink():
                raise ValueError(f"symlink record: {file}")
            result[file.relative_to(root).as_posix()] = file.read_bytes()
    return result


def validate(old, new):
    if not new.get(CHECKLIST):
        raise ValueError(f"missing source: {CHECKLIST}")
    for path, content in old.items():
        if path.startswith(TASKS) and not new.get(path, b"").startswith(content):
            raise ValueError(f"history overwritten/deleted: {path}; append a correction instead")
    records = {}
    for path, content in new.items():
        if not path.startswith(TASKS):
            continue
        task_id = Path(path).stem
        if not re.fullmatch(ID, task_id) or path != TASKS + task_id + ".md":
            raise ValueError(f"invalid task path: {path}")
        text = content.decode("utf-8")
        if not text.startswith(f"# {task_id} — ") or task_id in records:
            raise ValueError(f"invalid or duplicate identity: {path}")
        if text.count("\n## Wymagania pierwotne\n") != 1 or text.count("\n## Zdarzenia\n") != 1:
            raise ValueError(f"missing/duplicate task sections: {task_id}")
        requirements, history = text.split("\n## Zdarzenia\n")
        if not requirements.split("\n## Wymagania pierwotne\n")[1].strip():
            raise ValueError(f"empty requirements: {task_id}")
        events = []
        for line in history.splitlines():
            if not line.strip():
                continue
            if line.startswith("  ") and events:
                continue  # Verbatim multiline clarification, indented under its dated event.
            match = EVENT.fullmatch(line)
            if not match:
                raise ValueError(f"invalid event in {task_id}: {line[:80]}")
            when, status, reason = match.groups()
            date.fromisoformat(when)
            if events and when < events[-1][0]:
                raise ValueError(f"event date went backwards: {task_id}")
            events.append((when, status, reason))
        if not events:
            raise ValueError(f"missing event: {task_id}")
        records[task_id] = events[-1][1]
    if not records:
        raise ValueError("no task records")
    checklist = new[CHECKLIST].decode("utf-8")
    card = section(checklist, "AKTYWNE ZADANIE")
    validate_task(card)
    listing = section(checklist, "SPIS ZADAŃ")
    rows = {}
    for line in listing.splitlines():
        if not re.match(r"^\s*- \[", line):
            continue
        match = ROW.fullmatch(line)
        if not match:
            raise ValueError(f"invalid checklist row: {line[:100]}")
        checked, task_id, target, status, title = match.groups()
        if task_id != target or task_id in rows or records.get(task_id) != status:
            raise ValueError(f"duplicate, broken link or status mismatch: {task_id}")
        if (checked == "x") != (status in TERMINAL) or not title.strip():
            raise ValueError(f"invalid checkbox/title: {task_id}")
        rows[task_id] = status
    for task_id, status in records.items():
        if status not in TERMINAL and task_id not in rows:
            raise ValueError(f"open task disappeared from checklist: {task_id}")
    active = [key for key, status in records.items() if status == "ACTIVE"]
    if len(active) > 1:
        raise ValueError("at most one ACTIVE task is allowed")
    link = (f"**ZADANIE:** [{active[0]}](../{TASKS}{active[0]}.md)" if active
            else "**ZADANIE:** NONE")
    if card.count("**ZADANIE:**") != 1 or link not in card.splitlines():
        raise ValueError("active card must point to the ACTIVE record")
    return len(records), len(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--worktree", action="store_true")
    args = parser.parse_args()
    try:
        count, visible = validate(snapshot(args.root, "head"),
                                  snapshot(args.root, "worktree" if args.worktree else "index"))
        print(f"TASK_GUARD: PASS | records={count} | checklist={visible} | "
              f"source={'WORKTREE' if args.worktree else 'INDEX'}")
        return 0
    except (ValueError, OSError, UnicodeError) as error:
        print(f"TASK_GUARD: BLOCKED | {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
