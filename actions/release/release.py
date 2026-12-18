#!/usr/bin/env python3
"""Plan a release from CHANGELOG.md, and extract its notes.

    release.py plan [--changelog CHANGELOG.md]
    release.py notes vX.Y.Z [--changelog CHANGELOG.md] [--unreleased-empty]

`plan`, on main after a merge: the first version section of the CHANGELOG,
`## vX.Y.Z — YYYY-MM-DD`, is the version to release (RULES.md, "Versions of a
shared piece"). When it has no tag yet, prints `tag=vX.Y.Z` and `target=<sha>`,
the commit of the first-parent history of HEAD that added that heading (the
merge commit of the release pull request). Prints nothing when there is no
version section or when its tag exists: nothing to release.

`notes`: the body of the section of a version, up to the next `## ` heading or
a `---` line, without blank lines around. With --unreleased-empty (a release
from a pushed tag), the "Unreleased" section ("Non publié" in a French
CHANGELOG) must have no entry: otherwise the tag carries changes that the notes
do not describe.

Exit 1 with a message on stderr: a malformed version heading, no commit adding
it, no section or an empty one for the version, or an Unreleased section with
entries under --unreleased-empty.
"""

import argparse
import re
import subprocess
import sys

UNRELEASED = {"unreleased", "non publié"}
VERSION = re.compile(r"^## v[0-9]")
WELL_FORMED = re.compile(r"^## (v[0-9]+\.[0-9]+\.[0-9]+) — [0-9]{4}-[0-9]{2}-[0-9]{2}$")


class Refused(Exception):
    """A release that must not happen; the message says why."""


def sections(text):
    """The sections of a CHANGELOG, as (title, body) pairs, in order."""
    found, title, body = [], None, []
    for line in text.splitlines():
        if line.startswith("## "):
            if title is not None:
                found.append((title, body))
            title, body, closed = line[3:].strip(), [], False
        elif title is not None and not closed:
            if line.strip() == "---":
                closed = True
            else:
                body.append(line)
    if title is not None:
        found.append((title, body))
    return [(t, "\n".join(b).strip("\n")) for t, b in found]


def section(text, version):
    """The body of the section `## <version>` (exact version, not a prefix), or None."""
    for title, body in sections(text):
        if title == version or title.startswith(version + " "):
            return body
    return None


def unreleased(text):
    """The body of the Unreleased section, or '' when there is none."""
    for title, body in sections(text):
        if title.casefold() in UNRELEASED:
            return body
    return ""


def notes(text, version, unreleased_empty=False):
    if unreleased_empty and unreleased(text).strip():
        raise Refused("the Unreleased section of the CHANGELOG has entries: the tag must be "
                      "on the commit that turns it into the version section")
    body = section(text, version)
    if body is None:
        raise Refused(f"no section '## {version}' in the CHANGELOG")
    if not body.strip():
        raise Refused(f"the section '## {version}' of the CHANGELOG is empty")
    return body


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True)


def plan(text, changelog="CHANGELOG.md"):
    """(tag, target) to release, or None when there is nothing to release."""
    heading = next((l for l in text.splitlines() if VERSION.match(l)), None)
    if heading is None:
        return None
    m = WELL_FORMED.match(heading)
    if not m:
        raise Refused(f"malformed heading: '{heading}' (expected '## vX.Y.Z — YYYY-MM-DD')")
    tag = m.group(1)
    if git("rev-parse", "-q", "--verify", f"refs/tags/{tag}").returncode == 0:
        return None
    pattern = "^## " + re.escape(tag).replace(r"\-", "-") + " "
    log = git("log", "--first-parent", "--diff-merges=first-parent", "--no-patch", "-1",
              "--format=%H", "-G", pattern, "--", changelog)
    target = log.stdout.strip()
    if log.returncode != 0 or not target:
        raise Refused(f"no commit of the first-parent history adds '## {tag}' to {changelog}"
                      " (a shallow clone? check out with fetch-depth: 0)")
    return tag, target


def main(argv):
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("plan")
    p.add_argument("--changelog", default="CHANGELOG.md")
    n = sub.add_parser("notes")
    n.add_argument("version")
    n.add_argument("--changelog", default="CHANGELOG.md")
    n.add_argument("--unreleased-empty", action="store_true")
    args = parser.parse_args(argv)
    try:
        with open(args.changelog, encoding="utf-8") as fh:
            text = fh.read()
        if args.command == "plan":
            result = plan(text, args.changelog)
            if result is None:
                print("nothing to release", file=sys.stderr)
            else:
                print(f"tag={result[0]}\ntarget={result[1]}")
        else:
            print(notes(text, args.version, args.unreleased_empty))
    except (Refused, OSError) as e:
        print(f"release: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
