# agent-rules

The rules shared by the author's repositories (courses, articles, tools), for humans and agents: language, workflow (worktrees, commits, draft pull requests), principles (single source, linters, shared pieces as pinned submodules), tests and licenses. They are in [`RULES.md`](RULES.md); how to take up an issue (plan, journal, summary) is in [`plan-template.md`](plan-template.md); how to audit a repository (method, grid, report) is in [`audit-template.md`](audit-template.md); how to create, change and release a shared piece is in [`shared-pieces.md`](shared-pieces.md); what an open and reproducible course or research work offers its readers is in [`open-documents.md`](open-documents.md); how the texts are written is in [`writing.md`](writing.md), with one page per genre: [course](writing-course.md), [book](writing-book.md), [working document](writing-working-document.md), [article](writing-article.md), and one for the [slides](writing-slides.md) of a course.

## In a repository

As a submodule pinned on a tag:

```bash
git submodule add https://github.com/ocots/agent-rules rules
git -C rules checkout vX.Y.Z
```

Then the repository's `AGENTS.md` starts with its language and a pointer, and holds only its own rules:

```markdown
# AGENTS.md

Language of this repository: English.

The shared rules are in `rules/RULES.md` (submodule agent-rules): read them first. The rules below are specific to this repository and take precedence.
```

For Claude Code, a `CLAUDE.md` imports both:

```markdown
@rules/RULES.md
@AGENTS.md
```

## Release action

The release mechanism of every shared piece, as a composite action. A repository's `.github/workflows/release.yml` holds only its trigger and this call:

```yaml
on:
  push:
    branches: [main]
    paths: [CHANGELOG.md]
permissions:
  contents: write
jobs:
  release:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
        with:
          fetch-depth: 0
      - uses: ocots/agent-rules/actions/release@vX.Y.Z
```

Its inputs (a `verify` command, `dry-run`) are described in [`action.yml`](actions/release/action.yml). Tests: `python3 -m unittest discover -s tests`.

## Check action

Checks the shared rules that a program can check: `AGENTS.md` states the language of the repository, every submodule is pinned on a tag, the commits of a pull request follow Conventional Commits. In a workflow run on pull requests:

```yaml
      - uses: actions/checkout@v7
        with:
          fetch-depth: 0
      - uses: ocots/agent-rules/actions/check@vX.Y.Z
```

## Versions

As every shared piece (see [`shared-pieces.md`](shared-pieces.md)): a major version when a rule is removed or changes meaning, a minor one when a rule is added, a patch for wording. The changes are in [`CHANGELOG.md`](CHANGELOG.md).

## License

[MIT](LICENSE).
