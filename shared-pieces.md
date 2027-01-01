# Shared pieces

How to create, name, change and release a shared piece: a repository that others include (template, style, engine, publication, linter, conventions, these rules). Read it before one of these actions; using a pinned piece only needs [`RULES.md`](RULES.md).

## Home and name

For the accounts `ocourses`, `oresearchlab` and `ocots`:

- **It lives in the smallest account that covers all its users**: `ocourses` for the courses only, `oresearchlab` for the research works only, `ocots` when both use it.
- **Its name says what it is**, understandable alone and without the prefix of the account (`latex-template`, `design-tokens`, not `ocots-style`). The suffix `.dev` means the private twin of a public repository, and nothing else. Names inside the code (packages, commands, CSS variables) may keep a prefix. Where two organizations use the same name, write the owner: `ocourses/conventions`, `oresearchlab/conventions`.
- **It carries the GitHub topic `oc-infra`**, given when it is created, in every organization of the author.
- **A renamed repository is renamed in its users too**: the URL of the submodule, its local folder, the links. GitHub redirects the old git and web addresses, so never create a repository under an old name; it does not redirect a reusable workflow (`uses:`), whose callers are ready before the rename and merged right after it.

## Changing it

- **It knows nothing of the repositories that use it**: they pass it their paths and options.
- **In this order**: a pull request on its repository, a version, then the pointer moved in each repository that uses it, in a commit of its own.

## Versions

- [SemVer](https://semver.org/): major when a user must change (a name, an option, a path removed or renamed), minor for an addition or a change of rendering on purpose, patch otherwise.
- **A `CHANGELOG.md`** with a section per version, the most recent first. The section "Unreleased" collects the changes and becomes `## vX.Y.Z — date` in a pull request of its own.
- **Merging that pull request releases the version**: a workflow tags the merge commit and creates the GitHub release with that section as notes. Nobody tags by hand, and a repository that uses the piece moves its pointer once the workflow has finished. Running the workflow again creates a release that is missing. The workflow calls the action [`actions/release`](actions/release/action.yml) of this repository at a tag; a repository does not keep its own copy of it.
