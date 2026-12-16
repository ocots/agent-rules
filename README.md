# ocots-agents-rules

The rules shared by the author's repositories (courses, articles, tools), for humans and agents: language, workflow (worktrees, commits, draft pull requests), principles (single source, linters, shared pieces as pinned submodules) and the versions of shared pieces. They are in [`RULES.md`](RULES.md).

## In a repository

As a submodule pinned on a tag:

```bash
git submodule add https://github.com/ocots/ocots-agents-rules rules
git -C rules checkout vX.Y.Z
```

Then the repository's `AGENTS.md` starts with its language and a pointer, and holds only its own rules:

```markdown
# AGENTS.md

Language of this repository: English.

The shared rules are in `rules/RULES.md` (submodule ocots-agents-rules): read them first. The rules below are specific to this repository and take precedence.
```

For Claude Code, a `CLAUDE.md` imports both:

```markdown
@rules/RULES.md
@AGENTS.md
```

## Versions

As every shared piece (see `RULES.md`): a major version when a rule is removed or changes meaning, a minor one when a rule is added, a patch for wording. The changes are in [`CHANGELOG.md`](CHANGELOG.md).

## License

[MIT](LICENSE).
