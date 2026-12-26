# Shared rules

Rules for anyone, human or agent, working in a repository of the author (courses, articles, tools). Each repository includes this file as the submodule `rules/` and adds its own rules in its `AGENTS.md`, which take precedence where they differ.

## Language

- **Everything written in a repository is in its language**, stated at the top of its `AGENTS.md` ("Language of this repository: English.", « Langue de ce dépôt : français. »): README, documentation, notes, code comments, error messages, commit messages, pull request titles and descriptions, review comments.
- The author may discuss with an agent in another language; that does not change the language of what is written in the repository.

## Workflow

- **One worktree and one branch per topic**, from `main` (`feat/...`, `fix/...`, `docs/...`, `refactor/...`). Never commit on `main`.
- **Regular, atomic commits**, in [Conventional Commits](https://www.conventionalcommits.org/) (`feat(render): ...`, `docs: ...`). A commit written with an agent ends with its co-author trailer.
- **One pull request per branch**, opened as a **draft** as soon as the branch is pushed, and marked **ready for review** when the work is finished. The description says why, what changes for the reader, and what remains. Each paragraph is a single line (GitHub turns every line break into a break).
- **A plan before the work**, in the tracking file described by [`plan-template.md`](plan-template.md): what changes, the current state read in the code, the questions to the author with a recommendation each, the tests planned. When the issue asks for it, needs a decision of the author, changes what a reader sees or touches a shared piece, the plan waits for the author's answer before any change.
- **An audit of a repository** follows [`audit-template.md`](audit-template.md): read it before starting one.
- **The author merges.** An agent merges only a pull request that the author explicitly asks it to merge; that request does not extend to the next ones. It never pushes to `main` and never rewrites published history.
- **Before an action that is hard to undo or seen outside** (creating, moving or deleting a repository, publishing, tagging a release of a shared piece, writing to another repository), the agent asks the author, unless the author already asked for that action.

## Machine setup

- **Use the toolchains the machine already has.** Before installing anything, the agent checks the standard place of the version manager (`~/.elan` for Lean, `~/.juliaup` for Julia), which downloads itself the version a project pins, once for every project. A repository never installs its own copy of a toolchain.
- **Ask the author before installing a toolchain**, even without administrator rights: it changes the machine beyond the repository.
- **Warn before large downloads, and share them.** The agent says so before a build that downloads gigabytes (Mathlib), and uses the store or the cache that the build shares between checkouts and worktrees, rather than a copy in each.

## Principles

- **A single source of truth**: everything is written once, and everything that can be computed is computed.
- **Every rule that can be checked has a linter**, run by the build or the CI. The action [`actions/check`](actions/check/action.yml) checks the language of `AGENTS.md`, the pins of the submodules and the messages of the commits.
- **Shared pieces are submodules pinned on a tag** (template, style, publication, these rules). Never edit a submodule in place: the change is made in its repository and released, then the pointer moves here, in a commit of its own.
- **The shared pieces carry the GitHub topic `oc-infra`**: `gh search repos topic:oc-infra` lists them. Before creating, renaming, changing or releasing one, read [`shared-pieces.md`](shared-pieces.md).

## Tests

- **Every script and tool has automated tests, run by the CI on every pull request**: the shared pieces first, then the scripts of a course or an article.
- **A change of behaviour comes with its tests, in the same pull request.** A change that removes or weakens a test says why in its description.
- **A bug is reproduced by a test before it is fixed.** See the test fail for the reason of the bug (not for an error of the test), fix, then see it pass; it stays as the regression test. The description of the pull request says that it failed on `main`, with what message.
- **Test behaviour from the outside, at two levels.** Unit tests, the most numerous, call the functions on small inputs written in the test. Command tests run the script as a user does (arguments, exit code, output, files written): for each command, at least its normal case and one refusal.
- **Fixed expected outputs guard against regressions.** A script that produces files or reports has a small input and its expected output committed, and the test compares them. A change of output on purpose updates them in the same pull request.
- **A checker is tested on what it must reject**: each rule has at least one input it must flag, next to one it must accept.
- **Formats shared between pieces have contract tests** (a JSON file, a schema, a command line): one on the producer's side, and one on the reader's side, which reads a committed example.
- **Fakes rather than mocks, and only at the edge.** What is outside the repository (network, `gh`, a browser, LaTeX, the clock) is replaced by a small fake: a fake `gh` on the `PATH`, a local bare repository as the remote, a fixed date. Fast local tools (git, the file system) are used for real. The code under test is never mocked.
- **Tests are hermetic and fast.** They write only in temporary directories, use no network and nothing of the author's machine (no `~/...` path, no token), and give the same result on every run. Heavy tests (a LaTeX compilation, a browser) are marked as such and run in a job of their own.
- **Coverage is a guide, not a goal**: it finds untested code, and new code is covered; a percentage is not a target.

## Open documents

A course or a research work is a versioned project, open and reproducible, and its readers are invited to contribute. What this asks (what is said of the checks, formal proofs, reproduction, issues) is in [`open-documents.md`](open-documents.md): read it before changing what a document says about its reliability, its formal proofs or its publication.

## Writing

How the texts of the author are written is in [`writing.md`](writing.md), which leads to one page per genre (course, book, working document, article) and to one for slides: read it and the page of the genre before writing or revising the text of a document (not for code, documentation of tools or messages). Where the conventions pinned by a repository differ, they take precedence.

## Licenses

- **Code, tools and data: [MIT](https://opensource.org/license/mit)**, in a `LICENSE` file at the root, holder Olivier Cots. This covers every shared piece (the repositories with the topic `oc-infra`, these rules included), and the code and data of a course or an article.
- **Content: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)**: the texts, PDF, slides and sites of the courses and articles (the standard of HAL and Zenodo). A repository holding both says which parts are under which license.
- A third-party file keeps its own license; the `LICENSE` file names it.
