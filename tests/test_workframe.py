"""End-to-end tests that exercise the generated project through its normal CLI."""
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import time
import unittest
import zipfile

TEMPLATE = Path(__file__).resolve().parents[1]
AGENT = Path("🅓_SYSTEM/AGENT")
TASK = Path("🅑_ROADMAP/TASKS/TASK-0001.md")
CHECKLIST = Path("🅒_NOW/CHECKLIST.md")


class WorkframeTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.parent = Path(directory.name)
        self.project = self.parent / "Projekt próbny"
        self.env = {
            **os.environ,
            "GIT_AUTHOR_NAME": "Temple Test",
            "GIT_AUTHOR_EMAIL": "test@example.invalid",
            "GIT_COMMITTER_NAME": "Temple Test",
            "GIT_COMMITTER_EMAIL": "test@example.invalid",
            "GIT_CONFIG_NOSYSTEM": "1",
            "GIT_CONFIG_GLOBAL": os.devnull,
        }
        self.bootstrap = (sys.executable, TEMPLATE / "new_project.py", self.project,
                          "--alias", "proba", "--name", 'Próba: & "Unicode"',
                          "--description", r"Cel: \ i &")
        self.run_command(*self.bootstrap, cwd=self.parent)

    def run_command(self, *args, cwd=None, code=0, owner="agent-a", input_text=None):
        result = subprocess.run(
            args, cwd=cwd or self.project,
            env={**self.env, "WORKFRAME_SESSION_ID": owner}, text=True,
            input=input_text, capture_output=True, timeout=30
        )
        self.assertEqual(result.returncode, code, result.stdout + result.stderr)
        return result.stdout + result.stderr

    def git(self, *args, **kwargs):
        return self.run_command("git", *args, **kwargs)

    def start(self, *args, root=None, **kwargs):
        return self.run_command("bash", (root or self.project) / AGENT / "project_start.sh",
                                *args, cwd=self.parent, **kwargs)

    def worktree(self, *args, root=None, **kwargs):
        return self.run_command(sys.executable, (root or self.project) / AGENT / "worktree.py",
                                *args, **kwargs)

    def test_create_and_load_clean_project(self):
        self.assertEqual(self.git("rev-list", "--count", "HEAD").strip(), "1")
        self.assertEqual(self.git("status", "--porcelain"), "")
        self.assertEqual(self.git("remote"), "")
        self.assertEqual(self.git("config", "core.hooksPath").strip(), ".githooks")
        for path in ("REPOSITORIES", "starter", "INIT.md", "pakiet.py"):
            self.assertFalse((self.project / path).exists(), path)
        self.assertIn('Próba: & "Unicode"', (self.project / "AGENTS.md").read_text())
        self.assertIn(r"Cel: \ i &", (self.project / "README.md").read_text())
        self.assertIn("BLOCKED", self.run_command(*self.bootstrap, code=2))
        output = self.start()
        self.assertIn("STAN PRACY: READY", output)
        start, payload = output.split("\n", 1)
        payload, end = payload.split("\nFI_CONTEXT_END sha256=", 1)
        digest = hashlib.sha256(payload.encode()).hexdigest()
        self.assertEqual(start, f"FI_CONTEXT_BEGIN sha256={digest}")
        self.assertTrue(end.startswith(digest + "\n"))
        self.assertEqual(len(re.findall(r"^SOURCE: ", payload, re.M)), 6)
        self.assertIn("SESJA: CLOSED", self.worktree("end"))
        for document in self.project.rglob("*.md"):
            for target in re.findall(r"\]\(([^ )]+\.md)(?:#[^ )]+)?\)", document.read_text()):
                if "://" not in target:
                    self.assertTrue((document.parent / target).is_file(), (document, target))

    def test_generated_files_are_current_and_complete(self):
        self.assertIn('Próba: & "Unicode"', (self.project / "🅓_SYSTEM/AVATAR/Muaddib.md").read_text())
        skills = self.project / "🅓_SYSTEM/SKILL"
        copilot = (self.project / AGENT / "CO_PILOT.md").read_text()
        for skill in skills.glob("*.md"):
            self.assertIn(f"| {skill.stem} |", copilot)
            links = re.search(r"^cross_link: \[(.*)\]", skill.read_text(), re.M)
            for name in re.findall(r"[\w]+\.md", links.group(1) if links else ""):
                known = (skills / name, self.project / name, self.project / "🅓_SYSTEM/SOUL" / name)
                self.assertTrue(any(path.is_file() for path in known), (skill.name, name))
        for document in self.project.rglob("*.md"):
            text = document.read_text()
            if document.name != "_TEMPLATE_SKILL.md":
                self.assertNotRegex(text, r"\{\{(?!\.\.\.)", document)
            for stale in ("Fi AI OS", "Apple Silicon", "FI-0", "ask_user_input", "Gemini"):
                self.assertNotIn(stale, text, document)

    def test_package_for_another_owner(self):
        self.run_command(sys.executable, TEMPLATE / "pakiet.py", cwd=self.parent)
        with zipfile.ZipFile(TEMPLATE / "dist/Temple.zip") as archive:
            archive.extractall(self.parent / "obcy")
        project = self.parent / "obcy/Projekt"
        command = (sys.executable, self.parent / "obcy/Temple/new_project.py", project,
                   "--alias", "nowy", "--name", "Nowy")
        self.run_command(*command, cwd=self.parent, code=2)
        for owner in ("Anna $(touch x)", 'A" ; id', "A`id`"):
            self.run_command(*command, "--owner", owner, cwd=self.parent, code=2)
        self.run_command(*command, "--owner", "Marek", cwd=self.parent)
        self.assertIn("STAN PRACY: READY", self.start(root=project))
        self.assertIn("Marek", (project / "🅓_SYSTEM/AVATAR/Muaddib.md").read_text())
        for path in project.rglob("*"):
            if path.is_file() and path.suffix != ".pyc" and ".git" not in path.relative_to(project).parts:
                self.assertNotRegex(path.read_text(), r"\bF[iI]\b|(?i:gofans|fi_?ai_?os|damian|/root/)", path)

    def test_conversation_keeps_lease_across_shells(self):
        env = {k: v for k, v in self.env.items()
               if k not in {"WORKFRAME_SESSION_ID", "CLAUDE_CODE_SESSION_ID", "CODEX_THREAD_ID"}}
        def call(command, **identity):
            return subprocess.run([sys.executable, self.project / AGENT / "worktree.py", command],
                                  env={**env, **identity}, capture_output=True, text=True,
                                  timeout=30, start_new_session=True).returncode
        for variable in ("CLAUDE_CODE_SESSION_ID", "CODEX_THREAD_ID"):
            self.assertEqual(call("start", **{variable: "a"}), 0)
            self.assertEqual(call("checkpoint", **{variable: "a"}), 0)
            self.assertEqual(call("start", **{variable: "b"}), 3)
            self.assertEqual(call("end", **{variable: "a"}), 0)

    def test_sessions_overlap_and_integrate(self):
        with ThreadPoolExecutor(max_workers=2) as executor:
            outcomes = list(executor.map(
                lambda owner: subprocess.run(
                    ["bash", self.project / AGENT / "project_start.sh"],
                    cwd=self.parent, env={**self.env, "WORKFRAME_SESSION_ID": owner},
                    capture_output=True, text=True, timeout=30
                ), ("agent-a", "agent-b")
            ))
        self.assertEqual(sorted(result.returncode for result in outcomes), [0, 3])
        marker = self.project / ".claude/workframe/session.json"
        lease = json.loads(marker.read_text())
        winner = lease["owner"]
        loser = "agent-b" if winner == "agent-a" else "agent-a"
        self.assertIn("BLOCKED", self.start("--recover", owner=loser, code=3))

        worktree = Path(self.worktree("new", "dodaj-kod").strip())
        self.assertIn("STAN PRACY: READY", self.start(root=worktree, owner=loser))
        (worktree / "🅕_PRODUKT/app.txt").write_text("candidate\n")
        (self.project / "🅕_PRODUKT/app.txt").write_text("concurrent edit\n")
        self.assertIn("app.txt", self.worktree("overlap", root=worktree, code=5))
        self.assertIn("RECOVERY REQUIRED", self.worktree("end", root=worktree, owner=loser, code=4))
        (self.project / "🅕_PRODUKT/app.txt").unlink()
        self.git("add", "--", "🅕_PRODUKT/app.txt", cwd=worktree)
        self.assertIn("TASK_GUARD: PASS", self.git("commit", "-m", "Add candidate", cwd=worktree))
        self.assertIn("WSPÓLNE ŚCIEŻKI: brak", self.worktree("overlap", root=worktree))
        self.assertIn("SESJA: CLOSED", self.worktree("end", root=worktree, owner=loser))
        self.git("merge", "--ff-only", "praca-dodaj-kod")
        self.assertEqual((self.project / "🅕_PRODUKT/app.txt").read_text(), "candidate\n")
        self.git("worktree", "remove", str(worktree))

        lease["contact"] = time.time() - 901
        marker.write_text(json.dumps(lease))
        self.assertIn("RECOVERY REQUIRED", self.start(owner=loser, code=4))
        self.assertIn("READY", self.start("--recover", owner=loser))
        self.assertIn("BLOCKED", self.worktree("end", owner=winner, code=3))
        self.assertIn("CLOSED", self.worktree("end", owner=loser))

    def test_guard_checks_staged_history_and_context(self):
        task = self.project / TASK
        original = task.read_text()
        task.write_text(original.replace("Ustalić cel projektu", "Nadpisać cel projektu"))
        self.git("add", "--", TASK)
        task.write_text(original)
        self.assertIn("history overwritten", self.git("commit", "-m", "Invalid rewrite", code=1))
        self.git("add", "--", TASK)
        task.write_text(original + "- 2099-01-01 | DONE | Kryterium uzgodnione.\n")
        self.git("add", "--", TASK)
        self.assertIn("status mismatch", self.git("commit", "-m", "Missing checklist update", code=1))

        card = self.project / CHECKLIST
        card.write_text(card.read_text() + "\n## AKTYWNE ZADANIE\nDuplikat\n")
        result = self.start(code=2)
        self.assertIn("REHYDRATE: NEED-DATA", result)
        self.assertNotIn("FI_CONTEXT_BEGIN", result)
        self.assertFalse((self.project / ".claude/workframe").exists())

        hook = self.run_command(sys.executable, self.project / AGENT / "context_view.py", "action",
                                input_text=json.dumps({"tool_input": {"command": "git commit -m test"}}))
        self.assertIn("ENGINEERING GOVERNANCE", json.loads(hook)["hookSpecificOutput"]["additionalContext"])


if __name__ == "__main__":
    unittest.main()
