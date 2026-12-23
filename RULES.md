# Shared rules

Rules for anyone, human or agent, working in a repository of the author (courses, articles, tools). Each repository includes this file as the submodule `rules/` and adds its own rules in its `AGENTS.md`, which take precedence where they differ.

## Language

- **Everything written in a repository is in its language**, stated at the top of its `AGENTS.md` (English when it says nothing): README, documentation, notes, code comments, error messages, commit messages, pull request titles and descriptions, review comments.
- The author may discuss with an agent in another language; that does not change the language of what is written in the repository.

## Workflow

- **One worktree and one branch per topic**, from `main` (`feat/...`, `fix/...`, `docs/...`, `refactor/...`). Never commit on `main`.
- **Regular, atomic commits**, in [Conventional Commits](https://www.conventionalcommits.org/) (`feat(render): ...`, `docs: ...`). A commit written with an agent ends with its co-author trailer.
- **One pull request per branch**, opened as a **draft** as soon as the branch is pushed, and marked **ready for review** when the work is finished. The description says why, what changes for the reader, and what remains. Each paragraph is a single line (GitHub turns every line break into a break).
- **A plan before the work**, in the tracking file described by [`plan-template.md`](plan-template.md): what changes, the current state read in the code, the questions to the author with a recommendation each, the tests planned. When the issue asks for it, needs a decision of the author, changes what a reader sees or touches a shared piece, the plan waits for the author's answer before any change.
- **The author merges.** An agent merges only a pull request that the author explicitly asks it to merge; that request does not extend to the next ones. It never pushes to `main` and never rewrites published history.
- **Before an action that is hard to undo or seen outside** (creating, moving or deleting a repository, publishing, tagging a release of a shared piece, writing to another repository), the agent asks the author, unless the author already asked for that action.

## Machine setup

- **Use the toolchains the machine already has.** Before installing anything, the agent checks the standard place of the version manager (`~/.elan` for Lean, `~/.juliaup` for Julia): one installation is shared by every project, and the manager downloads itself the version a project pins (`lean-toolchain`, a juliaup channel) — the pinned versions of every project cost one download each, once. A repository never installs its own copy of a toolchain.
- **Ask the author before installing a toolchain.** Even user-level, without administrator rights, the installation changes the machine beyond the repository: it falls under the rule on actions that are hard to undo or seen outside.
- **Warn before large downloads, and share them.** The first build of a project pinned on a large library (Mathlib: several gigabytes of precompiled cache) downloads gigabytes once; the agent says so before starting. When the build shares the compiled dependencies between checkouts and worktrees (a store, a cache), the agent uses it as it is: a copy per checkout would multiply the volume.

## Principles

- **A single source of truth**: everything is written once, and everything that can be computed is computed.
- **Every rule that can be checked has a linter**, run by the build or the CI.
- **Shared pieces are submodules pinned on a tag** (template, style, publication, these rules). A shared piece knows nothing of the repositories that use it: they pass it their paths and options. To change it: a pull request on its repository, a tag, then the pointer moved in the repository that uses it, in a commit of its own. Never edit a submodule in place.
- **The shared pieces carry the GitHub topic `oc-infra`**, in every organization of the author: `gh search repos topic:oc-infra` lists them (or search `topic:oc-infra` on GitHub). A new shared piece gets the topic when it is created.
- **A shared piece lives in the smallest account that covers all its users**: in `ocourses` for the courses only, in `oresearchlab` for the research works only, in `ocots` when both use it. This rule and the next two are for these three accounts.
- **Its name says what it is**, understandable alone and without the prefix of the account (`latex-template`, `design-tokens`, not `ocots-style`). The suffix `.dev` means the private twin of a public repository, and nothing else. Names inside the code (packages, commands, CSS variables) may keep a prefix. Where two organizations use the same name, write the owner: `ocourses/conventions`, `oresearchlab/conventions`.
- **A renamed repository is renamed in its users too**: the URL of the submodule, its local folder, the links. GitHub redirects the old git and web addresses, so never create a repository under an old name; it does not redirect a reusable workflow (`uses:`), whose callers are ready before the rename and merged right after it.

## Tests

- **Every script and tool has automated tests, run by the CI on every pull request.** This holds for the shared pieces first (linters, build, publication, release and agent scripts), and for the scripts of a course or an article.
- **A change of behaviour comes with its tests, in the same pull request.** A new feature or option comes with tests of it. A fixed bug comes with a regression test, which fails before the fix and passes after. A change that removes or weakens a test says why in its description.
- **A bug is reproduced by a test before it is fixed.** Write the regression test first, run it and see it fail for the reason of the bug (not for an error of the test), then fix, then see it pass. A test that already passes before the fix does not test the bug. The description of the pull request says it: the test failed on `main`, with what message.
- **Test behaviour from the outside, at two levels.** Unit tests call the functions that parse, compute or decide, on small inputs written in the test: they are fast and most numerous. Command tests run the script as a user does (arguments, exit code, output, files written) in a temporary directory: for each command, at least its normal case and one refusal (bad input, missing file, wrong option).
- **Fixed expected outputs guard against regressions.** For a script that produces files or reports, a small input and its expected output are committed (a fixture and its golden file), and the test compares them. A change of output on purpose updates the expected output in the same pull request, so the reviewer sees it.
- **A checker is tested on what it must reject.** A linter or a check that never fails looks the same as one that works: each rule has at least one input it must flag (a negative witness), next to one it must accept.
- **Formats shared between pieces have contract tests.** When a piece produces what another reads (a JSON file, a schema, a CHANGELOG section, a command line), a test checks that format on the producer's side, and one on the reader's side reads a committed example of it.
- **Fakes rather than mocks, and only at the edge.** What is outside the repository (network, GitHub and `gh`, a browser, LaTeX, the clock) is replaced by a small fake: a fake `gh` put first on the `PATH`, a local bare git repository as the remote, a fixed date. Local tools that are fast and deterministic (git, the file system in a temporary directory) are used for real. The code under test is never mocked: a test that mocks it checks the mock.
- **Tests are hermetic and fast.** They write only in temporary directories, use no network and nothing of the author's machine (no `~/...` path, no token), and give the same result on every run. Heavy tests (a LaTeX compilation, a browser) are marked as such and run in a job of their own.
- **Coverage is a guide, not a goal.** It is measured to find untested code, and new code is covered; a percentage is not a target to reach by tests that check nothing.

## Open documents

A course or a research work is a versioned project, open and reproducible, and its readers are invited to contribute. What this asks (what is said of the checks, formal proofs, reproduction, issues) is in [`open-documents.md`](open-documents.md): read it before changing what a document says about its reliability, its formal proofs or its publication.

## Licenses

- **Code, tools and data: [MIT](https://opensource.org/license/mit)**, in a `LICENSE` file at the root, holder Olivier Cots. This covers every shared piece (the repositories with the topic `oc-infra`, these rules included), and the code and data of a course or an article.
- **Content: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)**: the texts, PDF, slides and sites of the courses and articles (the standard of HAL and Zenodo). A repository holding both says which parts are under which license.
- A third-party file keeps its own license; the `LICENSE` file names it.

## Versions of a shared piece

- [SemVer](https://semver.org/): major when a user must change (a name, an option, a path removed or renamed), minor for an addition or a change of rendering on purpose, patch otherwise.
- A `CHANGELOG.md` with a section per version, the most recent first; the section "Unreleased" collects the changes and becomes `## vX.Y.Z — date` in a pull request of its own. Merging it releases the version: a workflow tags the merge commit and creates the GitHub release with that section as notes. Nobody tags by hand. That workflow calls the action [`actions/release`](actions/release/action.yml) of this repository at a tag, the single source of this mechanism; a repository does not keep its own copy of it.
