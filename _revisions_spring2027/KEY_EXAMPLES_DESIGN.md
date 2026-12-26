# Key examples design (R14.1)

Written 2026-12-22. Planning only: no public page changes yet. Implements Q27 (public; an index over the existing
worked examples, not a second set; one printable PDF per page; flexible number of examples per skill).

## What a student sees

Four pages, one per exam unit (`key_examples_01.qmd` ... `_04.qmd`), plus an index `key_examples.qmd`. Each page
has one entry per skill (S1.1-S1.5 on page 1, and so on), in this shape (MATH 114's boxes, 341's content):

> ### S1.3 Separable and linear first-order equations
> Logan 1.2 and 1.3 · Notes 2 · Videos: Unit 1, S1.3
>
> ::: rule-box
> **Separable:** $x' = g(t)f(x)$ gives $\int dx/f(x) = \int g(t)\,dt + C$; each root of $f$ is a constant solution.
> **Linear:** $x' + p(t)x = q(t)$, $\mu = e^{\int p\,dt}$, $(\mu x)' = \mu q$.
> :::
>
> **Example A (straightforward).** Solve $x' - x = t$, $x(0) = 2$.
> Answer: $x = 3e^t - t - 1$. [Worked in Examples 2, Example 3](examples_02.qmd#example-3)
>
> **Example B (more involved).** Solve $x' = t^2/(1 - x^2)$, $x(0) = 0$, and find where the solution exists.
> Answer: $3x - x^3 = t^3$, for $|t| < \sqrt[3]{2}$. [Worked in Examples 2, Example 2](examples_02.qmd#example-2)
>
> *Watch for:* dividing by $f(x)$ loses the constant solutions; state the interval of existence.

**Proposed addition to Q27:** each example shows its **statement and final answer**, with the full solution one
click away. The page then works as a self-test (try it, check the answer, open the solution only if needed), and the
PDF is useful on paper, where links do not work. Solutions stay where they are; nothing is duplicated.

## Sources

- `examples_NN.qmd` pages (anchors `#example-N` already exist), the exam-style examples in the notes (Notes 1-5, 2.5,
  3.5, 3.6 so far), and the worked examples inside the notes. The new sections (Notes 2.5, 3.5, 3.6) have no examples
  page, so their entries link into the notes.
- Never: homework, practice-bank items, exam or review-page problems (those are self-tests of their own, and the
  answer keys are private).
- A new short example is written only where nothing fits (Q27); it goes on the examples page for that unit, not on
  the key-examples page, so the index rule holds.
- Notes headings that are cited get an explicit id (`{#ke-...}`) when the entry is written, so later edits to a
  heading's wording do not break the link.

## Data file (`key_examples.yml`, web repo)

```yaml
units:
  - unit: 1
    title: "First-order equations"
    exam: "Exam 1"
    skills:
      - id: S1.3
        title: "Separable and linear first-order equations"
        textbook: "Logan 1.2, 1.3"
        notes: [notes_02.qmd]
        result: |
          **Separable:** $x' = g(t)f(x)$ gives $\int dx/f(x) = \int g(t)\,dt + C$; each root of $f$ is a constant solution.
          **Linear:** $x' + p(t)x = q(t)$, $\mu = e^{\int p\,dt}$, $(\mu x)' = \mu q$.
        examples:
          - level: A
            link: examples_02.qmd#example-3
            label: "Examples 2, Example 3"
            statement: "Solve $x' - x = t$, $x(0) = 2$."
            answer: "$x = 3e^t - t - 1$"
          - level: B
            link: examples_02.qmd#example-2
            label: "Examples 2, Example 2"
            statement: "Solve $x' = t^2/(1 - x^2)$, $x(0) = 0$, and find where the solution exists."
            answer: "$3x - x^3 = t^3$, for $|t| < \sqrt[3]{2}$"
        watch_for: "Dividing by $f(x)$ loses the constant solutions; state the interval of existence."
```

`level` is A or B (more than one of each is allowed). `skill.id` must match SKILLS.md.

## Generator (`build_key_examples.py`, R14.2)

- Writes the four qmd pages and the index from the data file; the pages say "generated, edit key_examples.yml".
- **Checks:** every exam skill in SKILLS.md has an entry with at least one example; every `link` points to an
  existing file and an existing anchor (explicit `{#id}`); no link goes to a review page, homework or exam folder.
- **Answers:** each `answer` is copied from the linked example's boxed result, and a check compares the two
  (the boxed `\boxed{...}` text in the source), so an edit to an example flags a stale answer.
- **PDFs:** the generator also writes one LaTeX file per unit into the tex repo (`Handouts/KeyExamples/`, using
  `Styles/diffeq341print` for grayscale), built with LuaLaTeX like the formula sheets and study guides, and copied to
  `downloads/`. Links print as "Examples 2, Example 3" plus the page address, so the PDF is usable on paper. Target:
  one to three pages per unit.

## Navigation (R14.7)

Index page in the Resources menu next to Videos; each unit page linked from that unit's study guide, review page
and the syllabus Quick Reference; entries link to their skill's row on the videos page.

## Timing

R14.2 (generator) can be built now with the Unit 1 entries as its test data. Unit pages are written just before
each exam kit (R14.3-R14.6), when the examples pages they cite have been revised. Units 1 and 2 can be written as
soon as the generator exists, since their examples and exam kits are done.

## Decisions for the instructor

Decided 2026-12-22: statement + answer + link; PDFs through the tex repo with LuaLaTeX; Resources menu.


1. Show each example's statement and final answer on the page (recommended), or links only, as Q27 first described?
2. PDFs built through the tex repo with LuaLaTeX (recommended, same as the study guides), or with Quarto's PDF output
   from the web repo?
3. Key examples in the Resources menu with Videos (recommended), or in the top navbar as MATH 114 does?

## As built (R14.2, 2026-12-22)

- `build_key_examples.py` (web repo root) reads `key_examples.yml` and writes `key_examples.qmd` and
  `key_examples_0N.qmd`, plus `Handouts/KeyExamples/MATH341_KeyExamples_Unit0N.tex` in the tex repo; `--pdf`
  builds the PDFs with LuaLaTeX and copies them to `downloads/`; `--check` writes nothing; `--strict` also fails on
  missing skills.
- A unit page is written with `draft: true` until every skill of the unit has an entry, so Quarto leaves it out of
  the site; the index is a draft until the first unit is complete. Units with no entries get no page.
- Checks: skill ids from SKILLS.md and in the right unit; level A/B; every link has an explicit `{#id}` anchor in an
  existing file; no links to reviews, homework solutions, labs, downloads or other sites; each answer matches a
  `\boxed{...}` in the linked section (normalized), or `check_answer: false`. Tested with planted errors (broken
  anchor, stale answer, unknown skill, bad level, missing file, forbidden link): all reported, exit status 1.
- Boxes: `.rule-box` (solid frame on gray) and `.key-example` (thin left rule) in styles.css, grayscale-safe.
- Seed data: the S1.3 entry from this design; R14.3-R14.6 fill in the units.

## Navigation as built (R14.7, 2026-12-26)

- Resources menu: "Key Examples" (key_examples.qmd), after Study Tips.
- Syllabus Quick Reference (web, preamble.tex, generated tex): "Study resources: Key Examples, Exam Reviews, Study Tips". At a Glance: the same three.
- Review pages and study guides: Exam 1 links key_examples_01 directly; Exams 2-4 link the index, with "the Unit N page is posted before the exam". R14.4-R14.6 switch those to the unit pages when each unit is complete.
- examples.qmd: one paragraph pointing to the Key Examples pages.
