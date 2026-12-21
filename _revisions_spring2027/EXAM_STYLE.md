# Exam-style examples: standard and label (R12.1) — approved 2026-12-21

Drafted 2026-12-21. Decided earlier (Q17, 2026-12-01): a mixed approach, used sparingly. Slides keep definitions, recipes, figures and modeling examples in full; *selected* hand-skill examples appear on the slide as problem statements with an Exam-style label and are solved live; the long-form notes keep every full solution and the code. Pilot on `notes_02_r01` and one Laplace note, review after Unit 1 (R12.7). This file fixes the details. Planning only; no course file changed.

## Baseline (Fall 2026)

- Fall exams: 6, 9 and 6 problems on 100 points in 50 minutes. Exam 2 (9 problems) ran too long.
- Practice-bank timing estimates (`PracticeBank/times.json`, 94 items): median 6 minutes, range 2-12, 80% at 8 minutes or less.

## 1. What counts as exam-style

An exam-style example is a problem that could appear on the exam as written:
- **One skill** from SKILLS.md (two at most), named by its ID.
- **4-10 minutes** for a prepared student (typical 6), by hand, with the allowed exam aids: a scientific calculator and the exam's formula sheet (Q37).
- **Self-contained:** every symbol, unit and given fact is in the statement; no physics background assumed (Q26).
- **Exam format:** a short stem, then at most three parts (a)-(c). For a model, one part asks for an interpretation with units (R09: "What does this mean?").
- **Not exam-style:** proofs, derivations longer than a few lines, writing code, open-ended exploration. Reading Python output *is* exam-style for S1.4 and S4.5.
- **Distinct from the actual exam items:** adapted from `examples_NN` and the practice bank, never copied from an exam that will be used. The private exam tags (Q29) make overlaps easy to check.
- **Verified:** every answer checked with sympy/numpy; the check sits in folded code in the long-form notes.

## 2. How many and where

- **About one per content day on average, and at least two per skill before the exam that assesses it** (R12 acceptance: 21 skills means at least 42 across about 44 content days). Days that introduce a model or a concept may have none; worked-problems days (Laplace Mar 31, eigenvalues Apr 20) and review days have several.
- **Slides:** the problem statement only, in the Exam-style box, solved live at the board. No solution slide.
- **Long-form notes:** the same problem in the Exam-style box, followed by its full solution in a collapsed callout ("Show the solution"), so that students can try it first.
- **"Your turn":** on worked-problems and review days only, a second problem of the same kind follows, with its answer collapsed in the notes. This keeps the format sparing.
- **Examples pages** (`examples_NN`) are unchanged in format; their new problems also carry the skill ID in the heading.

## 3. The label

A single line at the top of the box:

**Exam-style** · S1.4 · about 6 min

```markdown
::: {.exam-style}
**Exam-style** · S1.4 · about 6 min

The amount of drug $x$ (mg) in a patient satisfies $x' = -0.2x$, $x(0) = 100$, with $t$ in hours.

(a) Use Euler's method with $h = 1\,\mathrm{h}$ to estimate $x(2)$.
(b) The exact value is $x(2) = 100e^{-0.4}$. Find the error.
(c) What does this mean? Would $h = 0.5\,\mathrm{h}$ give a larger or smaller error, and about how much?
:::

::: {.callout-tip collapse="true" title="Show the solution"}
...
:::
```

- **Time estimate:** use the practice-bank time for the most similar item, or the instructor's solve time times 2.5. Recalibrate after each exam (R12.6).
- **Styling (grayscale-safe, Q31):** a double border, which tells it apart from the Units check box (solid left border) and the What does this mean? box (dashed border). CSS (added to `styles.css` and `slides.css` on 2026-12-21):

```css
.exam-style {
  color: #1a202c; background-color: #ffffff;
  border: 4px double #333; border-radius: 6px;
  padding: 0.6em 1em; margin: 1em 0;
}
.exam-style p:first-child { margin-top: 0; }
.exam-style p:last-child { margin-bottom: 0; }
```

## 4. Link to exam length (input for R05.1)

The same unit of measure sizes the exams: **an exam is about 35-40 student-minutes of exam-style problems** (5-6 problems at about 6-7 minutes each, the instructor's own solve time about one third of the period), which leaves 10-15 minutes of slack in a 50-minute class. Fall Exam 2's nine problems would have been about 55-60 minutes. R05.1 decides this; it is stated here so that the examples and the exams use one scale.

## 5. Pilot and review

- **Pilot:** `notes_02_r01` (numerics, Feb 8-10) and Notes 7 (Laplace IVPs).
- **Review after Exam 1 (R12.7):** did students find the labeled examples useful? Did the times match? Then extend, revise or revert.
- **R12.6:** after each exam, note which in-class problems best predicted exam performance (BACKLOG).
