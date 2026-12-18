# Shared rules

Rules for anyone, human or agent, working in a repository of the author (courses, articles, tools). Each repository includes this file as the submodule `rules/` and adds its own rules in its `AGENTS.md`, which take precedence where they differ.

## Language

- **Everything written in a repository is in its language**, stated at the top of its `AGENTS.md` (English when it says nothing): README, documentation, notes, code comments, error messages, commit messages, pull request titles and descriptions, review comments.
- The author may discuss with an agent in another language; that does not change the language of what is written in the repository.

## Workflow

- **One worktree and one branch per topic**, from `main` (`feat/...`, `fix/...`, `docs/...`, `refactor/...`). Never commit on `main`.
- **Regular, atomic commits**, in [Conventional Commits](https://www.conventionalcommits.org/) (`feat(render): ...`, `docs: ...`). A commit written with an agent ends with its co-author trailer.
- **One pull request per branch**, opened as a **draft** as soon as the branch is pushed, and marked **ready for review** when the work is finished. The description says why, what changes for the reader, and what remains. Each paragraph is a single line (GitHub turns every line break into a break).
- **The author merges.** An agent never merges, never pushes to `main`, never rewrites published history.
- **Before an action that is hard to undo or seen outside** (creating, moving or deleting a repository, publishing, tagging a release of a shared piece, writing to another repository), the agent asks the author, unless the author already asked for that action.

## Principles

- **A single source of truth**: everything is written once, and everything that can be computed is computed.
- **Every rule that can be checked has a linter**, run by the build or the CI.
- **Shared pieces are submodules pinned on a tag** (template, style, publication, these rules). A shared piece knows nothing of the repositories that use it: they pass it their paths and options. To change it: a pull request on its repository, a tag, then the pointer moved in the repository that uses it, in a commit of its own. Never edit a submodule in place.

## Licenses

- **Code, tools and data: [MIT](https://opensource.org/license/mit)**, in a `LICENSE` file at the root, holder Olivier Cots. This covers every shared piece (the repositories with the topic `ocots-infra`, these rules included), and the code and data of a course or an article.
- **Content: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)**: the texts, PDF, slides and sites of the courses and articles (the standard of HAL and Zenodo). A repository holding both says which parts are under which license.
- A third-party file keeps its own license; the `LICENSE` file names it.

## Versions of a shared piece

- [SemVer](https://semver.org/): major when a user must change (a name, an option, a path removed or renamed), minor for an addition or a change of rendering on purpose, patch otherwise.
- A `CHANGELOG.md` with a section per version, the most recent first; the section "Unreleased" collects the changes and becomes `## vX.Y.Z — date` in a pull request of its own. Merging it releases the version: a workflow tags the merge commit and creates the GitHub release with that section as notes. Nobody tags by hand.
