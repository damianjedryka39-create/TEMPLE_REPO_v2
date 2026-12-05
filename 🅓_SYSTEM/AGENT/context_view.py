#!/usr/bin/env python3
"""Read-only views of canonical Markdown. No cache, writes, or model calls."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parents[2]
SOURCES = {
    "avatar": ("🅓_SYSTEM/AVATAR/Muaddib.md", None),
    "workflow": ("🅓_SYSTEM/WORKFLOW/WORKFLOW.md", None),
    "governance": ("🅓_SYSTEM/AGENT/CO_PILOT.md", r"7\. .+"),
    "task": ("🅒_NOW/CHECKLIST.md", r"AKTYWNE ZADANIE"),
    "blockers": ("🅒_NOW/STATE_OF_SYSTEM.md", r"TOP-3 BLOCKERS"),
    "lessons": ("LESSONS.md", r"⚡ ŻELAZNE.*"),
}
MODES = {
    "core": tuple(SOURCES),
    "session": ("lessons", "blockers", "task"),
    "governance": ("governance",),
}


def section(content, title):
    """Select exactly one H2 section, ignoring fenced code headings."""
    headings = []
    fence = None
    lines = content.splitlines(keepends=True)
    for index, line in enumerate(lines):
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line.rstrip("\r\n"))
        if marker:
            token, rest = marker.groups()
            if fence is None:
                fence = token
            elif token[0] == fence[0] and len(token) >= len(fence) and not rest.strip():
                fence = None
            continue
        heading = re.match(r"^ {0,3}##[ \t]+(.+?)(?:[ \t]+#+)?[ \t]*$", line.rstrip("\r\n"))
        if fence is None and heading:
            headings.append((index, heading.group(1)))
    matches = [n for n, (_, name) in enumerate(headings) if re.fullmatch(title, name)]
    if len(matches) != 1:
        raise ValueError(f"expected one section {title!r}, got {len(matches)}")
    n = matches[0]
    start = headings[n][0]
    end = headings[n + 1][0] if n + 1 < len(headings) else len(lines)
    if not "".join(lines[start + 1:end]).strip():
        raise ValueError(f"empty section {title!r}")
    return "".join(lines[start:end]).rstrip() + "\n"


def validate_task(card):
    for field in ("CEL", "GOTOWE GDY", "STAN", "DALEJ", "OGRANICZENIA", "ŹRÓDŁA"):
        if card.count(f"**{field}:**") != 1:
            raise ValueError(f"task requires exactly one field: {field}")
        body = re.search(r"^\*\*" + re.escape(field) + r":\*\*(.*?)(?=^\*\*[^\n]+:\*\*|\Z)",
                         card, re.MULTILINE | re.DOTALL)
        if body is None or not body.group(1).strip():
            raise ValueError(f"task field is empty: {field}")


def views(root, mode):
    result = []
    for key in MODES[mode]:
        path, title = SOURCES[key]
        content = (root / path).read_text(encoding="utf-8")
        if not content.strip():
            raise ValueError(f"empty source: {path}")
        selected = section(content, title) if title else content
        if key == "task":
            validate_task(selected)
        result.append((path, selected))
    return result


def render(parts):
    payload = "\n".join(f"SOURCE: {path}\n{content}" for path, content in parts)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    return f"FI_CONTEXT_BEGIN sha256={digest}\n{payload}\nFI_CONTEXT_END sha256={digest}\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=(*MODES, "measure", "action"))
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    try:
        if args.mode == "action":
            event = json.load(sys.stdin)
            command = event.get("tool_input", {}).get("command", "")
            if not isinstance(command, str):
                raise ValueError("tool_input.command must be text")
            # Context reminder, NOT an authorization gate or shell parser.
            # Conservative matches (including quoted commands) are harmless.
            if not re.search(r"\bgit\b[^\n;|&]*\bcommit\b", command):
                return 0
            parts = views(args.root, "governance")
            print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse",
                  "additionalContext": render(parts)}}, ensure_ascii=False))
            return 0
        parts = views(args.root, "core" if args.mode == "measure" else args.mode)
        if args.mode == "measure":
            entry = (args.root / "AGENTS.md").read_bytes()
            report = {path: len(content.encode("utf-8")) for path, content in parts}
            report["AGENTS.md"] = len(entry)
            print(json.dumps({"source_bytes": report, "total_source_bytes": sum(report.values()),
                              "core_output_bytes": len(render(parts).encode("utf-8")),
                              "excludes": "system prompt, tools, workspace memory, duplicate harness injection"},
                             ensure_ascii=False, indent=2))
        else:
            print(render(parts), end="")  # Emit only after every source passed validation.
    except (OSError, UnicodeError, ValueError, AttributeError) as error:
        print(f"REHYDRATE: NEED-DATA\nPROJECT: {args.root.name}\nMISSING: {error}\nCONF: 0.00", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
