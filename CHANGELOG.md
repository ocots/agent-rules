# Changelog

One section per version, the most recent first. The section "Unreleased" collects the changes of the pull requests; it becomes a version when the tag is pushed.

---

## Unreleased

### Changed

- **Name**: the repository is now `ocots/agent-rules` (it was `ocots/ocots-agents-rules`; the old URL redirects). The README gives the new URL, and the `AGENTS.md` it proposes says "(submodule agent-rules)" (#2).
- **Rule on licenses**: the shared pieces are named by their GitHub topic `ocots-infra`, not by a prefix `ocots-*` that the new names no longer carry.

### Added

- **License**: MIT ([`LICENSE`](LICENSE)).
- **Rule on licenses** (`RULES.md`): MIT for code, tools and data; CC BY 4.0 for the content of courses and articles.

---

## v0.1.0 — 2026-12-16

### Added

- `RULES.md`: language (each repository states its own, English by default), workflow (worktrees, Conventional Commits, draft pull requests, the author merges, asking before actions that are hard to undo), principles (single source, linters, shared pieces as pinned submodules), versions of shared pieces. Extracted from the `AGENTS.md` of `oresearchlab/adjoint-method-unconstrained.dev`.
