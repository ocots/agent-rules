# Plan template

How to take up an issue: the plan agreed with the author before the work, then the journal and the summary of the work, in a single tracking file. Keep it short: its purpose is to agree on what will be done before doing it, not to write a document.

## When the plan waits for the author

Write the plan, share it and **wait for the author's answer before changing anything** when the issue:

- asks for it (label `question`, or words such as "to be framed before coding");
- needs a decision of the author: a choice of content, of rendering, or a return on a decision already made;
- changes what a reader sees (a page, a PDF, the slides) or an interface other repositories use (an option, a command, a file format, a path);
- touches a shared piece, or more than one repository.

Otherwise (a clear bug, a local fix), the plan is a few lines and the work starts at once.

## Where it lives

- In the **tracking file** of the work: `.agents/runs/<slug>.md` in a repository that has an `.agents/` folder, or else the description of the pull request. It is the plan, then the journal, then the summary. One work has one tracking file. A review pass of the text of a course is the exception: its file is the one that the conventions of the courses name.
- When the plan waits for the author, it is also posted as a **comment on the issue**, where the author answers.

## How long it lives

A tracking file in `.agents/runs/` lives as long as its branch: `main` keeps none. Before the merge:

1. What is still useful leaves the file: the decisions and the checks go to the description of the pull request, what remains to be done goes to an issue.
2. The last commit of the branch deletes the file, and the description of the pull request keeps a permalink to its last version (`…/blob/<commit>/.agents/runs/<slug>.md`).

When the work goes on in another pull request, its state goes to a comment on the issue.

## Template

````markdown
# <branch> — tracking

<Shared pieces applied, one line each: name, version (commit).>
Issue: #N

## What and why

<Two or three sentences: what changes, for whom, why now.>

## Current state

<What the code does today and where (file:line), found by reading it: the facts the plan
rests on. What is already decided by a convention or a computation is said so.>

## Plan

<What changes, piece by piece, with each piece in its repository. Shared first: what can
serve other repositories goes into a shared piece (see Principles).>

## Questions for the author

<Each question with its recommendation and the reason for it. None: say so.>

## Out of scope

<What is noticed but not done here; an issue for each item that deserves one.>

## Checks

<The tests written for this change, and for each, before the code: what it checks and, for a
bug, how it must fail on `main` (the message). After: its result on the state before the change
("fails on `main`: yes, 6 of 8") and on the new one. The build or command run; what can only be
checked by hand.>

## Journal

<One entry per batch of work: what was done, commits.>

## Summary

<What changed, what was checked, what remains to check by hand.>
````

## Filling it in

- **Shared pieces applied**: their version and commit, for instance `git -C rules describe --tags --always`, so that a rule cited in the plan can still be read in a few months.
- **Recommendations, not lists of options**: every question to the author comes with the option the plan recommends and why. The author decides; the plan does not leave the work of comparing to them.
- **Facts read, not guessed**: the current state cites the files read. What was not checked (a rendering in a browser, a phone) is written as such.
- **Tests come with the plan**: it says which tests the change brings, before the code. For a bug, the summary gives the proof that the test failed on `main` (`RULES.md`, Tests).
- **A new function, in small steps**: one behaviour at a time: a test, its failure, the least code that makes it pass, then the next behaviour. Start with the normal case, then what must be refused (bad input, missing file). A step that needs a decision of the author goes to the questions, not into the code.
- **A decision that comes up during the work** and was not in the plan stops the work: it goes to the author as a question, then into the plan.
