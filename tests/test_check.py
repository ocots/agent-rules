"""actions/check/check.py: the language of AGENTS.md, the pins of the submodules, the commits.

    python3 -m unittest discover -s tests
"""

import importlib.util
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "actions/check/check.py"
spec = importlib.util.spec_from_file_location("check", SCRIPT)
check = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check)

ENV = {**os.environ, "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_SYSTEM": os.devnull,
       "GIT_AUTHOR_NAME": "a", "GIT_AUTHOR_EMAIL": "a@example.org",
       "GIT_COMMITTER_NAME": "a", "GIT_COMMITTER_EMAIL": "a@example.org"}


class Language(unittest.TestCase):
    def test_stated(self):
        for line in ("Language of this repository: English.", "Langue de ce dépôt : français.",
                     "**Language of this repository**: English."):
            self.assertEqual(check.language(f"# Title\n\n{line}\n"), [], line)

    def test_not_stated(self):
        for text in ("# Title\n\nRead the rules.\n", "Language of this repository:\n"):
            self.assertIn("does not state the language", check.language(text)[0])

    def test_no_file(self):
        self.assertEqual(check.language(None), ["AGENTS.md: missing"])


class Subjects(unittest.TestCase):
    def test_accepted(self):
        self.assertEqual(check.subjects([
            "abc feat: x", "abc fix(site): x", "abc feat(api)!: x", "abc docs(poly): améliore",
            'abc Revert "feat: x"']), [])

    def test_refused(self):
        for subject in ("Update README", "feat x", "feat:", "feature: x", "fixup! feat: x",
                        "feat(): x"):
            self.assertEqual(len(check.subjects([f"abc {subject}"])), 1, subject)


class Command(unittest.TestCase):
    """The script as the action runs it, on a repository with a submodule. The remote of the
    submodule is a local repository."""

    def setUp(self):
        self.folder = Path(tempfile.mkdtemp(prefix="check-"))
        self.addCleanup(shutil.rmtree, self.folder, True)
        self.piece, self.repo = self.folder / "piece", self.folder / "repo"
        for r in (self.piece, self.repo):
            self.git(self.folder, "init", "-q", "-b", "main", str(r))
        self.pin = self.commit(self.piece, "feat: first", "a.txt", "1")
        self.commit(self.repo, "docs: instructions", "AGENTS.md",
                    "Language of this repository: English.\n")
        (self.repo / ".gitmodules").write_text(
            f'[submodule "my rules"]\n\tpath = rules\n\turl = {self.piece}\n')
        self.git(self.repo, "add", ".gitmodules")
        self.move_pin(self.pin)

    def git(self, where, *args):
        return subprocess.run(["git", *args], cwd=where, env=ENV, check=True,
                              capture_output=True, text=True).stdout.strip()

    def commit(self, where, message, name, text):
        (where / name).write_text(text, encoding="utf-8")
        self.git(where, "add", name)
        self.git(where, "commit", "-qm", message)
        return self.git(where, "rev-parse", "HEAD")

    def move_pin(self, commit):
        self.git(self.repo, "update-index", "--add", "--cacheinfo", f"160000,{commit},rules")
        self.git(self.repo, "commit", "-qm", "chore: pin the rules")

    def run_script(self, *args):
        return subprocess.run([sys.executable, str(SCRIPT), *args], cwd=self.repo, env=ENV,
                              capture_output=True, text=True)

    def test_a_pin_on_a_tag_light_or_annotated(self):
        self.git(self.piece, "tag", "v0.1.0")
        self.assertEqual(self.run_script().returncode, 0)
        annotated = self.commit(self.piece, "feat: second", "a.txt", "2")
        self.git(self.piece, "tag", "-a", "v0.2.0", "-m", "v0.2.0")
        self.move_pin(annotated)
        r = self.run_script()
        self.assertEqual((r.returncode, r.stdout), (0, ""))

    def test_a_pin_between_two_tags_is_refused(self):
        self.git(self.piece, "tag", "v0.1.0")
        self.move_pin(self.commit(self.piece, "feat: second", "a.txt", "2"))
        r = self.run_script()
        self.assertEqual(r.returncode, 1)
        self.assertIn("submodule rules:", r.stdout)

    def test_an_unreachable_submodule_is_not_a_success(self):
        shutil.rmtree(self.piece)
        r = self.run_script()
        self.assertEqual(r.returncode, 2)
        self.assertIn("ls-remote", r.stderr)

    def test_only_the_commits_since_the_base_without_merges(self):
        self.git(self.piece, "tag", "v0.1.0")
        self.commit(self.repo, "An old message", "b.txt", "1")
        base = self.git(self.repo, "rev-parse", "HEAD")
        self.git(self.repo, "switch", "-qc", "topic")
        self.commit(self.repo, "feat: good", "c.txt", "1")
        self.git(self.repo, "switch", "-q", "main")
        self.git(self.repo, "merge", "-q", "--no-ff", "-m", "Merge the topic", "topic")
        self.assertEqual(self.run_script("--base", base).returncode, 0)
        self.commit(self.repo, "Bad message", "c.txt", "2")
        r = self.run_script("--base", base)
        self.assertEqual(r.returncode, 1)
        self.assertIn("Bad message", r.stdout)
        self.assertEqual(len(r.stdout.splitlines()), 1)

    def test_an_unknown_base(self):
        self.git(self.piece, "tag", "v0.1.0")
        self.assertEqual(self.run_script("--base", "absent").returncode, 2)

    def test_no_agents_and_no_submodule(self):
        self.git(self.repo, "rm", "-qf", "--cached", "rules", ".gitmodules", "AGENTS.md")
        self.git(self.repo, "commit", "-qm", "chore: empty")
        r = self.run_script()
        self.assertEqual((r.returncode, r.stdout), (1, "AGENTS.md: missing\n"))


if __name__ == "__main__":
    unittest.main()
