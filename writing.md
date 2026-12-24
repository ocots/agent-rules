# Writing

How the author's texts are written, whatever they are: a course, a book, an article, a working document. A page per genre says only what changes there; read the one of your text, and only the rules it cites from another:

| Genre | Reader | Page |
|---|---|---|
| course | a student, with fixed hours and an exam | [`writing-course.md`](writing-course.md) |
| book | a doctoral student, a postdoctoral researcher, an engineer, alone | [`writing-book.md`](writing-book.md) |
| working document | the author first, then a researcher | [`writing-working-document.md`](writing-working-document.md) |
| article | a researcher who knows the field | [`writing-article.md`](writing-article.md) |

The slides of a course have their own page, [`writing-slides.md`](writing-slides.md), read after the one for a course.

This is a guide. A passage that breaks a rule for a good reason stays as it is, and the reason is written next to it in the source. The aim is a text that carries its reader, not a text that ticks boxes.

Every rule has a stable identifier: cite it rather than copy it. The examples are in French or in English, since the rules hold in both. The last section says which rules a program checks.

---

## Language and notation (`WRI`)

- **WRI1. Write whole sentences.** Telegraphic notes, arrows in place of verbs and private abbreviations leave the reader to rebuild the reasoning.
- **WRI2. In French, « nous » guides and « on » reasons.** « Nous » announces, links and refers (« Nous montrons dans cette section… »); « on » computes and deduces (« On pose », « On en déduit »). Instructions are in the infinitive (« Montrer que »). In English, "we" does both.
- **WRI3. One notion, one word, one notation.** A second word makes the reader look for a second notion. Before replacing one by the other, check that they do mean the same; if there is a doubt, the author decides.
- **WRI4. Say why, not that it is easy.** "Clearly", « il est facile de voir que » give no reason, and discourage the reader who does not see it. Give the reason in a few words, or a reference.
- **WRI5. Leave to the tools what they do.** Numbers, references, spacing and the notations that have a macro are never typed by hand: they stay right when the text changes. Never invent a macro: look for it, or ask.

## The thread

A reader who goes from one block (definition, statement, example) to the next should always know why the next one is there.

- **WRI6. Never two blocks without a sentence between them.** Exceptions: a proof after its statement, a remark, a series of exercises, a collection of examples presented once.
- **WRI7. The sentence before a block says why it comes**: the question it answers, what it gives, what it will be used for, or where it comes from. Test: without the words of announcement, is there any information left?

  > Before: « Nous avons le résultat suivant. »
  >
  > After: « Cette limite, quand elle existe, ne laisse aucune place à l'ambiguïté : une suite ne s'approche que d'un seul réel. »
- **WRI8. A result is used after it is stated.** What follows it, and its proof, shows what it is for: a sentence that interprets it, an example, a counter-model, a figure, the next result. If nothing comes to mind, ask whether the result has its place.
- **WRI9. Between two blocks, one sentence can do both**: use the first and bring in the second. Do not write two.
- **WRI10. Say it once, then refer to it.** A particular case refers to the general result instead of proving it again. A hypothesis shared by several statements is set once, before them (but see WRI11).

## Statements and proofs

- **WRI11. A statement that is cited from elsewhere stands alone.** It has all its hypotheses and introduces its objects, even if the text has just done so: the reader who follows a reference sees only the statement. A statement that is never cited can rely on the text around it.
- **WRI12. A definition states one condition.** The objects are introduced just before it, unless it is cited from afar.
- **WRI13. A proof shows where each hypothesis is used.** The reader then sees why it is there, and what fails without it. A long proof begins with its idea, and its steps are visible.

## Examples, models and remarks

- **WRI14. An example says what it shows**, in the sentence before it or in its title. What applies a result to a given object is an example: neither a proposition nor a remark.
- **WRI15. The hypotheses of an important theorem are put to the test**: a model satisfies them all, a counter-model satisfies all but one and the conclusion fails ([`open-documents.md`](open-documents.md), FRM3).
- **WRI16. A remark can be skipped.** It opens on something else: another setting, a point of history, a warning. Test: if it is removed, does the reader miss something later? If so, its content belongs in the text. A clarification of what precedes belongs there too.

## Figures

- **WRI17. The text cites a figure before it appears, and says what to look at.** The caption is short and can be understood alone.
- **WRI18. Draw what a sentence explains badly**: a geometric idea, a behaviour, a comparison. A figure that only repeats the text is removed.

---

## What is checked

| Guarantee | What it means | Rules |
|---|---|---|
| exact | no warning: the rule is followed, or its exception is written in the source | WRI6, that there is some text between two blocks |
| signal | a place to look at; no warning proves nothing | WRI16, a long run of remarks |
| none | a human or an agent reads the text | all the others |

The two checks exist in the engine that builds the courses, on their Quarto sources. Elsewhere, nothing is checked by a program.
