#!/usr/bin/env python3
"""Check that a repository follows the shared rules that a program can check.

    check.py [--base REF]

In the current git repository, at HEAD:

- AGENTS.md exists and states the language of the repository (RULES.md, "Language"):
  a line "Language of this repository: English." or « Langue de ce dépôt : français. »
- every submodule is pinned on a tag of its repository (RULES.md, "Principles"). The tags
  are read from its URL, so the submodules need not be checked out.
- with --base, the messages of the commits since REF, merges excepted, follow Conventional
  Commits (RULES.md, "Workflow").

Prints every fault, one per line. Exit 0 when there is none, 1 otherwise, 2 when a check
could not be made (unknown REF, unreachable submodule).
"""

import argparse
import re
import subprocess
import sys

LANGUAGE = re.compile(r"^\W*(Language of this repository|Langue de ce dépôt)\W*:\W*\w+", re.M)
TYPES = "build|chore|ci|docs|feat|fix|perf|refactor|revert|style|test"
# git and GitHub write the subject of a revert themselves
SUBJECT = re.compile(rf'^(({TYPES})(\([^()]+\))?!?: \S|Revert ")')


class Impossible(Exception):
    """A check that could not be made; the message says why."""


def git(*args):
    r = subprocess.run(["git", *args], capture_output=True, text=True)
    if r.returncode != 0:
        raise Impossible(f"git {' '.join(args)}: {r.stderr.strip()}")
    return r.stdout


def language(text):
    """The faults of AGENTS.md, whose text is None when the file is missing."""
    if text is None:
        return ["AGENTS.md: missing"]
    if not LANGUAGE.search(text):
        return ['AGENTS.md: does not state the language ("Language of this repository: ...")']
    return []


def subjects(lines):
    """The faults of commits, given as "<short hash> <subject>" lines."""
    return [f"commit {sha}: not a Conventional Commit: {subject}"
            for sha, _, subject in (line.partition(" ") for line in lines)
            if not SUBJECT.match(subject)]


def tagged(ls_remote):
    """The commits that have a tag, from the output of `git ls-remote --tags`."""
    return {line.split("\t")[0] for line in ls_remote.splitlines()}


def submodules():
    """The submodules at HEAD: (path, url, commit)."""
    if not git("ls-tree", "HEAD", "--", ".gitmodules"):
        return []
    config = git("config", "--blob", "HEAD:.gitmodules", "--list")
    values = dict(line.split("=", 1) for line in config.splitlines())
    found = []
    for key, path in values.items():
        if key.startswith("submodule.") and key.endswith(".path"):
            entry = git("ls-tree", "HEAD", "--", path).split()
            if entry and entry[1] == "commit":
                found.append((path, values[key[:-len("path")] + "url"], entry[2]))
    return found


def check(base=None):
    has_agents = git("ls-tree", "HEAD", "--", "AGENTS.md")
    faults = language(git("show", "HEAD:AGENTS.md") if has_agents else None)
    for path, url, commit in submodules():
        if commit not in tagged(git("ls-remote", "--tags", url)):
            faults.append(f"submodule {path}: {commit[:7]} is not a tag of {url}")
    if base:
        log = git("log", "--no-merges", "--format=%h %s", f"{base}..HEAD")
        faults += subjects(log.splitlines())
    return faults


def main(argv):
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--base", help="check the commits since this one")
    args = parser.parse_args(argv)
    try:
        faults = check(args.base)
    except Impossible as e:
        print(f"check: {e}", file=sys.stderr)
        return 2
    for fault in faults:
        print(fault)
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
