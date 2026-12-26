# Audit template

How to audit a repository, most often a shared piece: a short report, the author's answer, then small pull requests. An audit says what is true today and repairs what can be repaired without changing the use; it is not a rewrite.

## Method

1. **Check again every fact the audit starts from**: an issue, a note or an older audit describes the repository on the day it was written. A finding goes to the report only after it was read in the code or run.
2. **Go through the grid** below, on an up-to-date `main`.
3. **Try the tool on faulty inputs** (a missing file, a wrong option, a malformed document, an empty folder), and not only read its code: this is what finds the most defects. A command that succeeds when it should refuse is a defect.
4. **Post the report** as a comment on the issue of the audit.
5. **Wait for the author's answer** on what changes the use: an option, a name, a format, a removal, a release, a setting of the repository. A clear defect that changes none of these can already be repaired in a draft pull request.
6. **Small pull requests, with their tests**, one per topic, then one version. What is not done becomes an issue, or is left out on purpose and said so. Then the issue of the audit is closed.

## Grid

1. **Role**: the README says in one sentence what the repository is for, then who uses it and how; nothing in it is out of date.
2. **Code**: short and well named functions, no duplicate, no dead code, clear errors; a large file is split when it helps to read it.
3. **Tests**: the normal case, what must be refused, the regressions, the formats other repositories read; no network.
4. **CI**: green on `main`, its actions up to date.
5. **Versions**: nothing waiting for a release, a readable changelog, pins up to date.
6. **Obsolete**: old names, options without a user, remains of a migration.
7. **Open issues**: those already done, those to do, those to close.
8. **Common rules**: [`RULES.md`](RULES.md) is followed, and [`shared-pieces.md`](shared-pieces.md) for a shared piece.

## Template of the report

````markdown
## Audit of `<owner>/<repository>` (<version>)

**In short**: <one or two sentences: its state, and what matters most.>

## What is fine

<The facts checked, with their figures: tests, CI, versions.>

## Repaired, in draft pull requests

<One line per pull request: what was wrong, what it changes.>

## To decide

<One item per decision of the author, each with a recommendation and its reason.>

## Not checked

<What was not run or not read, and the known limits. None: say so.>
````

The report holds on one screen: a point of the grid where all is well takes a few words, or none.
