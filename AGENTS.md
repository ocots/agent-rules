# Instructions for agents

Language of this repository: English.

The rules are in [`RULES.md`](RULES.md): they apply here too. Specific to this repository:

- **Every agent reads `RULES.md` at each session: keep it short.** What only some tasks need goes to a file of its own, and `RULES.md` says when to read it.
- **A rule is written once.** The other files cite it.
- **The rules name no course and no article.** What is specific to a repository goes in its own `AGENTS.md`.
- Run `python3 -m unittest discover -s tests` and `python3 actions/check/check.py` before every push.
