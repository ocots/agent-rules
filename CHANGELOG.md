# Changelog

One section per version, the most recent first. The section "Unreleased" collects the changes of the pull requests; it becomes `## vX.Y.Z — YYYY-MM-DD` in the pull request that releases the version, and merging that pull request tags it.

---

## v0.11.1 — 2027-01-01

### Fixed

- `actions/release`: a version whose tag exists without its GitHub release gets its release, on that tag; the action said "nothing to release". A tag on another commit than the one that adds the section is refused, and so is a failure of `gh`. For ocourses/conventions#116.

### Changed

- `shared-pieces.md`: a repository moves its pointer once the release workflow has finished.

---

## v0.11.0 — 2027-01-01

### Changed

- `open-documents.md`: the folder of the verification scripts is `code/checks/`, not `code/verifications/` (VRF1). A work that uses the older name renames it; `ocots/doc-engine` says so. The shared file is `common.jl`, and `./build checks` replaces the runner of a work.

---

## v0.10.0 — 2027-01-01

### Added

- `open-documents.md`: verification scripts (`VRF`). Where a counterexample or a numerical check is kept (`code/verifications/`), how it is named, written and run, and that it is published with the work. For #31.
- `open-documents.md`: numerical results (`NUM`). What a text says about a number: where it comes from, its digits, the step or tolerance of an approximation, a fair comparison of methods, a conclusion that says no more than the computation. For #30.

---

## v0.9.0 — 2026-12-27

### Changed

- `open-documents.md`: every page of a site has a button "Suggest or report" (CTB1), and the place in an issue form takes one line per statement (CTB2). For ocourses/demo-course.dev#213.

---

## v0.8.0 — 2026-12-26

### Added

- **Writing** (`writing.md`): the rules common to all the texts of the author, whatever their genre (`WRI`): language and notation, the thread, statements and proofs, examples and remarks, figures, and what a program checks.
- **Writing a course** (`writing-course.md`): what changes for a course (`CRS`).
- **Writing a book, a working document, an article** (`writing-book.md`, `writing-working-document.md`, `writing-article.md`): what changes for each (`BOK`, `WKD`, `ART`).
- **Writing slides** (`writing-slides.md`): what changes for the slides of a course (`SLD`).
- **Audit template** (`audit-template.md`): how to audit a repository: the method, the grid and the report.
- `RULES.md`: when to read them.

### Changed

- `plan-template.md`: a tracking file in `.agents/runs/` lives as long as its branch; before the merge, what is still useful goes to the pull request or to an issue, and the last commit deletes the file.

---

## v0.7.0 — 2026-12-23

### Removed

- `actions/release`: the input `tag` (release from a pushed tag), which no repository uses. A version is released by merging its pull request.

### Changed

- **`AGENTS.md` states the language of its repository**, always (`RULES.md`, Language): there is no default any more, since several repositories in French said nothing.
- **`RULES.md` is shorter**: how to create, name, change and release a shared piece moves to `shared-pieces.md`, read only for these actions (section "Versions of a shared piece" included). "Tests" and "Machine setup" say the same in fewer words. No rule is removed.
- `plan-template.md`: one work has one tracking file; the review pass of a course's text keeps the one its conventions name.
- **The author merges** (`RULES.md`, Workflow): an agent may merge a pull request that the author explicitly asks it to merge, one at a time. The rule said "never", which the practice and the next rule contradicted.

### Added

- **The action `actions/check`**: `AGENTS.md` states the language, every submodule is pinned on a tag, the commits of a pull request follow Conventional Commits. Each repository calls it from its CI when it is ready.
- `AGENTS.md` and `CLAUDE.md`: the instructions of this repository itself.

---

## v0.6.0 — 2026-12-23

### Added

- **Rules on the home and the name of a shared piece** (`RULES.md`, Principles): the smallest account that covers all its users; a name that says what it is, without the prefix of the account; what to change, and in which order, when a repository is renamed (#2).

---

## v0.5.0 — 2026-12-22

### Added

- **Open documents** (`open-documents.md`): a course or a research work is a versioned project, open and reproducible. Openness (`OPN`), formal proofs (`FRM`), reproduction (`RPR`), contributions (`CTB`). The conventions of the courses and of the research works cite it (#13).

---

## v0.4.0 — 2026-12-21

### Added

- **Rule on machine setup** (`RULES.md`): use the toolchains already installed at their standard place (`~/.elan`, `~/.juliaup`), which share one installation between every project; ask the author before installing one; warn before large downloads (the precompiled cache of Mathlib: several gigabytes) and use the sharing mechanism of the build rather than a copy per checkout or worktree.

---

## v0.3.0 — 2026-12-21

### Changed

- **Topic of the shared pieces**: `oc-infra` (it was `ocots-infra`): "oc" stands for both Olivier Cots and optimal control, which suits the control-toolbox repositories too. The 16 repositories carrying it were updated; the rule on licenses names it.

### Added

- **Plan template** (`plan-template.md`) and the rule that points to it (`RULES.md`, Workflow): the tracking file of a work (what and why, current state, plan, questions for the author with a recommendation each, out of scope, checks, journal, summary), and when the plan waits for the author before any change.
- **Rule on bugs** (`RULES.md`, Tests): a bug is reproduced by a test, written and seen failing before the fix; the pull request says that the test failed on `main`. The plan template asks for that proof in its checks, and for small steps (a test, its failure, the least code) when adding a function.
- **Rule on shared pieces** (`RULES.md`, Principles): they carry the topic `oc-infra`, and `gh search repos topic:oc-infra` lists them.

---

## v0.2.0 — 2026-12-18

### Changed

- **Rule on versions of a shared piece**: a version is released by merging the pull request that turns "Unreleased" into `## vX.Y.Z — date`; a workflow tags it. No tag pushed by hand.
- **Release workflow**: tags on merge, as the rule now says (it created the release from a pushed tag).

- **Name**: the repository is now `ocots/agent-rules` (it was `ocots/ocots-agents-rules`; the old URL redirects). The README gives the new URL, and the `AGENTS.md` it proposes says "(submodule agent-rules)" (#2).
- **Rule on licenses**: the shared pieces are named by their GitHub topic `ocots-infra`, not by a prefix `ocots-*` that the new names no longer carry.

### Added

- **Action `actions/release`**: the release mechanism of the shared pieces, single source of the copies that each repository kept (`notes-de-version` in four versions, an inline `awk` here). It tags the commit of main that adds the version section and releases it, or releases a pushed tag; its script is tested (`tests/`), and this repository's release workflow calls it. The rule on versions says to call it.
- **Rule on tests** (`RULES.md`): every script and tool has tests run by the CI; a change of behaviour comes with its tests (a fixed bug with a regression test); unit and command tests, expected outputs, negative witnesses for checkers, contract tests between pieces, fakes at the edge rather than mocks, hermetic tests, coverage as a guide.
- **License**: MIT ([`LICENSE`](LICENSE)).
- **Rule on licenses** (`RULES.md`): MIT for code, tools and data; CC BY 4.0 for the content of courses and articles.

---

## v0.1.0 — 2026-12-16

### Added

- `RULES.md`: language (each repository states its own, English by default), workflow (worktrees, Conventional Commits, draft pull requests, the author merges, asking before actions that are hard to undo), principles (single source, linters, shared pieces as pinned submodules), versions of shared pieces. Extracted from the `AGENTS.md` of `oresearchlab/adjoint-method-unconstrained.dev`.
