"""actions/release/release.py: the version to release, the commit to tag, the notes.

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

SCRIPT = Path(__file__).resolve().parents[1] / "actions/release/release.py"
spec = importlib.util.spec_from_file_location("release", SCRIPT)
release = importlib.util.module_from_spec(spec)
spec.loader.exec_module(release)

CHANGELOG = """# Changelog

One section per version.

---

## Unreleased

---

## v0.2.0 — 2026-11-01

### Added

- one
- two

---

## v0.1.0 — 2026-10-30

- first
"""


class Notes(unittest.TestCase):
    def test_section_without_the_rest(self):
        self.assertEqual(release.notes(CHANGELOG, "v0.2.0"), "### Added\n\n- one\n- two")

    def test_last_section_runs_to_the_end(self):
        self.assertEqual(release.notes(CHANGELOG, "v0.1.0"), "- first")

    def test_section_ends_at_next_heading_without_separator(self):
        text = "## v0.2.0 — 2026-11-01\n\n- two\n\n## v0.1.0 — 2026-10-30\n\n- first\n"
        self.assertEqual(release.notes(text, "v0.2.0"), "- two")

    def test_subsections_are_kept(self):
        self.assertIn("### Added", release.notes(CHANGELOG, "v0.2.0"))

    def test_missing_version_refused(self):
        with self.assertRaisesRegex(release.Refused, "no section '## v0.3.0'"):
            release.notes(CHANGELOG, "v0.3.0")

    def test_empty_section_refused(self):
        text = CHANGELOG.replace("- first\n", "")
        with self.assertRaisesRegex(release.Refused, "is empty"):
            release.notes(text, "v0.1.0")

    def test_exact_version_not_a_prefix(self):
        # Regression: `\b` after the version let v1.2.1 take the section of v1.2.1-rc.1,
        # and v0.2 that of v0.2.0.
        text = "## v1.2.1-rc.1 — 2026-01-01\n\n- rc\n\n## v1.2.1 — 2026-01-02\n\n- final\n"
        self.assertEqual(release.notes(text, "v1.2.1"), "- final")
        with self.assertRaises(release.Refused):
            release.notes(CHANGELOG, "v0.2")

    def test_heading_with_only_the_version(self):
        self.assertEqual(release.notes("## v1.0.0\n\n- x\n", "v1.0.0"), "- x")

    # -- release from a pushed tag: Unreleased must be empty ----------------
    def test_unreleased_with_entries_refused_for_a_pushed_tag(self):
        text = CHANGELOG.replace("## Unreleased\n", "## Unreleased\n\n- not yet released\n")
        with self.assertRaisesRegex(release.Refused, "Unreleased section"):
            release.notes(text, "v0.2.0", unreleased_empty=True)
        self.assertEqual(release.notes(text, "v0.2.0"), "### Added\n\n- one\n- two")

    def test_unreleased_in_french(self):
        text = CHANGELOG.replace("## Unreleased\n", "## Non publié\n\n- à venir\n")
        with self.assertRaises(release.Refused):
            release.notes(text, "v0.2.0", unreleased_empty=True)

    def test_empty_unreleased_or_none_accepted(self):
        self.assertTrue(release.notes(CHANGELOG, "v0.2.0", unreleased_empty=True))
        text = CHANGELOG.replace("## Unreleased\n", "")
        self.assertTrue(release.notes(text, "v0.2.0", unreleased_empty=True))


class Plan(unittest.TestCase):
    """`plan` in a real git repository: main with merge commits, as on GitHub."""

    def setUp(self):
        self.repo = Path(tempfile.mkdtemp(prefix="release-test-"))
        self.addCleanup(shutil.rmtree, self.repo, True)
        self.cwd = os.getcwd()
        self.addCleanup(os.chdir, self.cwd)
        self.git("init", "-q", "-b", "main")
        os.chdir(self.repo)

    def git(self, *args):
        r = subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *args],
                           cwd=self.repo, check=True, capture_output=True, text=True)
        return r.stdout.strip()

    def commit(self, changelog, message="change"):
        (self.repo / "CHANGELOG.md").write_text(changelog, encoding="utf-8")
        self.git("add", "CHANGELOG.md")
        self.git("commit", "-q", "-m", message)
        return self.git("rev-parse", "HEAD")

    def merge(self, branch, changelog, extra=None):
        """A pull request on `branch`, merged into main with a merge commit."""
        self.git("switch", "-q", "-c", branch)
        self.commit(changelog, f"on {branch}")
        if extra:
            (self.repo / "other.txt").write_text(extra, encoding="utf-8")
            self.git("add", "other.txt")
            self.git("commit", "-q", "-m", "more")
        self.git("switch", "-q", "main")
        self.git("merge", "-q", "--no-ff", branch, "-m", f"Merge {branch}")
        return self.git("rev-parse", "HEAD")

    def test_nothing_without_a_version_section(self):
        self.commit("# Changelog\n\n## Unreleased\n\n- soon\n")
        self.assertIsNone(release.plan(Path("CHANGELOG.md").read_text()))

    def test_the_merge_commit_that_adds_the_version_is_the_target(self):
        self.commit("# Changelog\n\n## Unreleased\n\n- one\n")
        merge = self.merge("release/v0.1.0",
                           "# Changelog\n\n## Unreleased\n\n---\n\n## v0.1.0 — 2026-10-30\n\n- one\n",
                           extra="x")
        self.commit("# Changelog\n\n## Unreleased\n\n- later\n\n---\n\n"
                    "## v0.1.0 — 2026-10-30\n\n- one\n", "later change")
        self.assertEqual(release.plan(Path("CHANGELOG.md").read_text()), ("v0.1.0", merge))

    def test_nothing_when_the_tag_exists(self):
        self.commit("## v0.1.0 — 2026-10-30\n\n- one\n")
        self.git("tag", "v0.1.0")
        self.assertIsNone(release.plan(Path("CHANGELOG.md").read_text()))

    def test_the_most_recent_version_is_planned(self):
        self.commit("## v0.1.0 — 2026-10-30\n\n- one\n")
        self.git("tag", "v0.1.0")
        merge = self.merge("release/v0.2.0",
                           "## v0.2.0 — 2026-11-01\n\n- two\n\n## v0.1.0 — 2026-10-30\n\n- one\n")
        self.assertEqual(release.plan(Path("CHANGELOG.md").read_text()), ("v0.2.0", merge))

    def test_dots_in_the_version_are_literal(self):
        # v0.1.0 must not be found in a commit that added `## v0x1x0 `.
        self.commit("## v0x1x0 — 2026-10-30\n\n- one\n")
        with self.assertRaisesRegex(release.Refused, "malformed"):
            release.plan(Path("CHANGELOG.md").read_text())
        text = "## v0.1.0 — 2026-10-30\n\n- one\n"
        with self.assertRaisesRegex(release.Refused, "no commit"):
            release.plan(text)

    def test_malformed_heading_refused(self):
        for heading in ["## v0.1.0", "## v0.1.0 - 2026-10-30", "## v0.1 — 2026-10-30",
                        "## v0.1.0 — 30/10/2026"]:
            with self.subTest(heading=heading):
                with self.assertRaisesRegex(release.Refused, "malformed heading"):
                    release.plan(heading + "\n\n- x\n")


class Command(unittest.TestCase):
    """The script as the action runs it: output, exit code, messages."""

    def run_script(self, *args, changelog=CHANGELOG):
        folder = Path(tempfile.mkdtemp(prefix="release-cmd-"))
        self.addCleanup(shutil.rmtree, folder, True)
        subprocess.run(["git", "init", "-q"], cwd=folder, check=True)
        (folder / "CHANGELOG.md").write_text(changelog, encoding="utf-8")
        return subprocess.run([sys.executable, str(SCRIPT), *args], cwd=folder,
                              capture_output=True, text=True)

    def test_notes(self):
        r = self.run_script("notes", "v0.1.0")
        self.assertEqual((r.returncode, r.stdout), (0, "- first\n"))

    def test_notes_refused(self):
        r = self.run_script("notes", "v9.9.9")
        self.assertEqual(r.returncode, 1)
        self.assertEqual(r.stdout, "")
        self.assertIn("release: no section '## v9.9.9'", r.stderr)

    def test_plan_with_nothing_to_release_prints_nothing(self):
        r = self.run_script("plan", changelog="# Changelog\n")
        self.assertEqual((r.returncode, r.stdout), (0, ""))
        self.assertIn("nothing to release", r.stderr)

    def test_missing_changelog(self):
        r = self.run_script("notes", "v0.1.0", "--changelog", "absent.md")
        self.assertEqual(r.returncode, 1)
        self.assertIn("absent.md", r.stderr)

    def test_unknown_command(self):
        self.assertEqual(self.run_script("publish").returncode, 2)


if __name__ == "__main__":
    unittest.main()
