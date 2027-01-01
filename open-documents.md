# Open documents

What a course or a research work of the author offers its readers: a **versioned project, open and reproducible**, rather than a frozen document. It evolves; anyone can check it, redo it, and say what is wrong. The conventions of the courses and those of the research works cite this file and add what is specific to them.

Every rule has a stable identifier (`OPN2`, `RPR1`): cite it rather than copy it.

---

## Openness (`OPN`)

- **OPN1. A living work.** A released version does not change and can always be cited; the work goes on in the next one. The changelog says what changed. An article sent to a journal, or the lecture notes of a given year, is one version of the work, not its end.
- **OPN2. Confidence comes from several means, and none is enough alone.** Each one shows something different:

  | Means | What it brings | What a reader can do |
  |---|---|---|
  | human proof | the argument, and why it holds | read it, redo it |
  | formal proof (Lean) | a proof checked by a computer | compile it again, compare its statement with the text |
  | models and counter-models | a statement put to the test | look for others |
  | simulation, computation | a result that can be observed | run it again, change the parameters |

  A work uses those that suit it. None is required for every statement.
- **OPN3. Say what was checked, and only that.** A work never lets the reader believe in a check that was not made. What is not checked, or not systematically, is said plainly: a reader then knows where to look.
- **OPN4. What a claim rests on is public**, in the public repository of the work and at the same version: code, data, formal proofs. What cannot be public (data under a license, a file that is too large) is named, with the reason.
- **OPN5. Exception: the sources of the text are not published.** The text itself is public, whole, in the PDF and on the site; the files it is written in, the views and the build stay in the private `.dev` repository. What is reproducible is what the work claims (proofs, computations, figures, data), not the making of the PDF or of the site.

## Formal proofs (`FRM`)

- **FRM1. What Lean checks.** Lean checks that a proof proves the *formal* statement. It does not check that this statement says the same as the text: a wrong definition or one hypothesis too many goes unnoticed. The pages that show formal proofs say it.
- **FRM2. Adding confidence that both say the same.** Several means, to be used as needed:
  - link the definitions rewritten in the work to those of Mathlib, by a theorem of equivalence;
  - give models and counter-models, with the same definitions as the statement (FRM3);
  - read the definitions and the formal statements next to the text, without the proofs. The author does not do it systematically (OPN3), and any reader can;
  - have the formal statement translated back by someone, or an agent, who has not read the text, then compare.
- **FRM3. What each example detects.**

  | Example | What it shows | The error it detects |
  |---|---|---|
  | model | an object satisfies all the hypotheses | contradictory hypotheses |
  | borderline model | it satisfies them only just | a hypothesis that is too strong |
  | counter-model | it satisfies all the hypotheses but one, and the conclusion fails | a useless hypothesis, a conclusion that is always true |

  For "every increasing sequence that is bounded above converges", a constant sequence is a borderline model: without it, "strictly increasing" written by mistake in the formal statement would go unnoticed. A hypothesis for which no counter-model is known is perhaps useless, or only convenient for the proof: say it.
- **FRM4. The formal version of an example says all that its text says.** If the text says that a sequence is bounded by 2 and not increasing, the formal statement has both.

## Verification scripts (`VRF`)

A statement is often checked by a short computation: a counterexample, a gradient against finite differences, a value computed again. What makes a check worth keeping is that anyone can run it again.

- **VRF1. Each kind of computation has its place.**

  | What | Where |
  |---|---|
  | a computation that writes the data of a figure | `code/experiments/` |
  | a counterexample or a numerical check of a statement, or of a figure, that writes no data | `code/checks/` |
  | a formal proof | `lean/` |
  | a counterexample that the reader must see | in the text, next to the statement |

  A check that is kept is not left in a temporary directory. The folder is `checks`, not `verifications`: a work that has the older name renames it.
- **VRF2. One script per statement, named after its label.** `def:tir` gives `def-tir.jl`. For a claim of the running text, the label of its section. A file shared by several scripts is `common.jl`, as in `code/experiments/`: it carries no label, and it is not run. No runner is kept: the engine runs the scripts (`./build checks`).
- **VRF3. The header says what is checked.** Which statement (and its chapter), then what the computation shows. It reads without opening the audit or the issue that asked for it.
- **VRF4. The script judges its own result.** It compares with a written tolerance (RPR4) and stops with an error when the claim is false. It takes a few seconds, fixes its seed (RPR3), and needs no package if it can do without.
- **VRF5. A computation that confirms does not prove.** The proof is in the text. A counterexample, on the other hand, is enough to refute. A text never presents a check as a proof (OPN3).
- **VRF6. The folder has a README.** It says how to run all the scripts (`./build checks`), or those whose name contains a word, and lists each script with its statement and what it shows. Whoever changes a statement runs again the scripts that cover it.
- **VRF7. Published with the work.** The scripts are public, at the same version (OPN4), and `REPRODUCE.md` lists them (RPR1).

  Example, `def-tir.jl`:

  ```julia
  # Statement: def:tir (chapter 6).
  # Counterexample: if f⁰ is only C¹, the Hamiltonian system can have several solutions, ...
  include("common.jl")

  @testset "two solutions from (0, 0)" begin
      @test rk4(field, [0.0, 0.0], 0, 1)[1] == 0
      @test rk4(field, [1e-14, 0.0], 0, 1; N=20000)[1] ≈ 1 atol = 0.05
  end
  ```

## Numerical results (`NUM`)

What a text says about a number it prints. Reproducing the computation (RPR) lets a reader redo it; these rules let them judge what the number means.

- **NUM1. A value says where it comes from.** A formula, a script (its name, and the parameters it was run with) or a source: a reader can tell which. A value that nobody can trace back does not appear.
- **NUM2. A value is printed with the digits that are right.** The number of digits follows the accuracy, not the number of digits the machine gives. A rounded value is not used in the next computation as if it were exact: the computation takes the value, and the text says when it uses a printed one.
- **NUM3. An approximation says its step or its tolerance, and its stopping criterion.** The result does not change at the printed precision when the step or the tolerance is refined; a script checks it (VRF).
- **NUM4. A comparison of methods is a fair one.** The same problem, the same discretization, the same start and the same stopping criterion for all; the text says what is measured (iterations, integrations, time).

  > « All the methods solve the same discretized problem, by the explicit Euler scheme with N = 100 steps: only the unknown and the algorithm change. Start: u = 0. Stop: the L² norm of the gradient under 1e-6. An "integration" is one solve of an equation of the size of the state. »
- **NUM5. A conclusion says no more than the computation.** A result obtained for these parameters is not a statement for all of them; a value computed once does not show that a method always works (VRF5).

## Reproduction (`RPR`)

- **RPR1. A page "Reproduce".** The public repository has a file `REPRODUCE.md`, linked from its README and from the site. For a reader who does not know the project, it says:
  - where the files are, and which one gives which statement, figure or table;
  - what to install, at which versions;
  - the commands, one part at a time, then all together;
  - for each part, how long it takes, how much it downloads, on what machine this was measured;
  - what one should obtain, and how to compare.
- **RPR2. One command, and its parts.** `./reproduce` runs everything; `./reproduce lean` or `./reproduce code` runs one part. It announces large downloads before it starts, installs nothing without asking, and ends with a summary: what was reproduced, what differs, what was skipped and why. It only runs the commands of the page: a reader can do the same by hand.
- **RPR3. Pinned environments.** The versions of the languages and of the packages are fixed in files (`lean-toolchain`, `lake-manifest.json`, `Manifest.toml`, `uv.lock`…). A random computation fixes its seed.
- **RPR4. Expected results come with the version.** Numbers are compared with a stated tolerance; figures are compared by their data, not by their image.
- **RPR5. Tested as a reader would do it.** Before a release, `./reproduce` runs from a fresh clone of what will be public, in the CI. For a part that is too long for the CI, the page gives the date and the machine of its last full run.
- **RPR6. Limits are written.** What a reader cannot reproduce is on the page: the PDF and the site themselves (OPN5), a computation that needs a special machine.

## Contributions (`CTB`)

- **CTB1. Readers are invited to contribute**, where they may find an error: home page of the site, pages "Formalisation" and "Reproduce", README, and the PDF. The message has a direct link to a new issue of the *public* repository. It is generated by the build from the address of that repository:

  > This work is open and evolves. You can read it, redo its proofs and run its computations again. **Found an error, a gap, a result you cannot reproduce? [Open an issue](https://github.com/<owner>/<name>/issues/new/choose)**: even a doubt or a question helps.

  > Ce travail est ouvert et il évolue. Vous pouvez le relire, refaire ses preuves et relancer ses calculs. **Une erreur, un oubli, un résultat que vous n'arrivez pas à reproduire ? [Ouvrez une issue](https://github.com/<owner>/<name>/issues/new/choose)** : même un doute ou une question est utile.

  On a site, every page also has a button "Suggest or report" ("Proposer ou signaler"): the reader ticks the statements concerned, and the form opens with the version and the place already filled in.
- **CTB2. Issue forms** in the public repository, short: an error in the mathematics; a formal statement that does not say the same as the text; a result not reproduced; a suggestion (another proof, a model, a counter-model, an unclear passage). They ask for the version and the place, never for a solution. The place takes one line per statement: its name and number, a link to the page and to its formal proof if there is one, and its key, by which the issues about a statement can be found.
- **CTB3. An error is corrected in public.** The issue gets an answer. A confirmed error is corrected in a new version, the changelog says what was wrong and links the issue, and the issue is closed with the number of that version. The old version stays available.
- **CTB4. Contributors are thanked by name** in the changelog, if they agree.
- **CTB5. Pull requests.** The public repository is written by the publication tool: a pull request cannot be merged there as it is. The author carries the change over to the source and credits its author; the README says so.
