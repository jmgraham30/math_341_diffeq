# Content review, Spring 2027 (started 2026-12-26)

Review of the notes (long form and slides), examples and additional topics for accuracy, clarity and thoroughness, unit by unit in exam order. Clear errors are fixed directly (one commit per unit); judgement calls are listed under "For the instructor". Numbers in worked examples were rechecked by computation (Python/SymPy); edited pages were re-rendered with Quarto 1.11.10.

## Homework and the apps (2026-12-26)

Already used: slope field app (HW1), Phase Plane Explorer (HW9, HW10). Added, with answer keys (tex repo cbd04b0):

- HW4 car suspension, new part (d): Oscillator Explorer check of the bounce time, the displacement at 1 s, and critical vs twice-critical damping (which car settles within 1 mm first).
- HW6 problem 2(c): compare resonance (omega = 3) with forcing at omega = 2.8 (beats) in the Oscillator Explorer.
- HW9 "A parameter": slide a in the Phase Plane Explorer and watch the type change at a = 0 and a = 1.
- Not added: Numerical Methods Explorer (Lab 2 and the HW2 error table already do this, with more thinking); slope-field slider for HW3 bifurcations (the skill is the hand sketch).
- Found while doing this: the HW9 key called a = 0 a star node; it is a degenerate (improper) node (A is not -I). Fixed.

## Unit 1 (Notes 1, 2, 2.5, 3 through S1.5; Examples 1, 2, 2.5; slides)

### Fixed

- **Notes 1 and slides: notation.** The classification sections, Examples 5-6 and the exam-style example wrote y(t); now x(t), matching the rest of the course and HW1. Added a short "Notation in this course" note (many books and videos write y(x)). The Key Examples entry for that exam-style example (key_examples.yml, page, LaTeX handout, PDF) was updated to match.
- Notes 1: "Because differentiation is a linear operation, solutions come in families" is the wrong reason; now "each integration brings in an arbitrary constant".
- Notes 1: autonomy defined for any order ("t does not appear explicitly"); Example 4 (Euler's equation) now also says non-autonomous (notes and slides); "§1.2" pointer now "Notes 2".
- Notes 1 slides: the "Next" line pointed to separable equations only; now matches the notes (slope fields, separable and linear; Logan 1.1.3, 1.3, 1.4).
- Notes 2, Example 6 (x' = 2 sqrt(x) e^{-t}/t, x(1) = 4): the interval claim "(0, b) for some b > 1" was wrong. The solution needs sqrt(x) >= 0, which holds for t >= t* ~ 0.065, and it exists on (t*, infinity), levelling off at x ~ 4.92. Also, the integral formula was called "implicit"; it is explicit.
- Notes 2: the unified formula x = x_inf + (x0 - x_inf)e^{-pt} called x_inf "the stable equilibrium" without p > 0; the summary said the solution "always" splits into transient + steady state (notes and slides). Both now qualified.
- Notes 2: "the mechanical-electrical analogy noted in Notes 1" (Notes 1 has none, and the table compares cooling with RC circuits); reworded. Goals list numbering (items 6-7 were bullets).
- Notes 3: the subcritical pitchfork prose said "all equilibria disappear simultaneously"; the origin remains (the unstable pair merges into it and it becomes unstable). Fixed in notes and slides. Removed a duplicated sentence in the saddle-node section. "Looking ahead" now points to Notes 9-13 and says the Hopf bifurcation is beyond the course.
- Notes 3 slides: the closing "Next" line skipped Notes 3.5 and 3.6 and said "the pitchfork becomes the Hopf bifurcation"; now matches the notes.
- Examples 1: the family 1/(1 + Ae^{-t}) was called "the general solution"; it misses the equilibrium x = 0. Qualified.
- Examples 2.5, Example 3: 0.3 sin^2(pi t/6) has period 6 months, not 12 (it peaks twice a year). Example 1: modified Euler's error is about 6x smaller than Euler's at h = 0.5, not 8x.

### Checked and correct

Every number in the worked examples and exam-style examples of Notes 1, 2, 2.5 and 3 (Unit 1 part) and Examples 1, 2, 2.5, including the Euler/modified Euler/RK4 tables, the error-ratio tables, the step-size estimates (Notes 2.5 Example 4: h = 0.05 gives 0.083 mg; constant ~1.65), the cooling, savings, drug, harvesting and RL-circuit examples.

### For the instructor (judgement calls, not changed)

- Notes 2, Example 4 (and similar): ln|x| = rt + C becomes x = Ce^{rt} with the constant silently renamed. One sentence (the new C is +-e^C, and C = 0 gives back the equilibrium x = 0 lost when dividing by x) would close a common gap; the singular-solutions section covers the idea later.
- Notes 3 calls equilibria "unstable" only when arrows point away on both sides and treats semi-stable separately. Many texts count semi-stable as unstable. Fine as long as exams use the same three words.
- Examples 3-5 (Notes 4-5) say on the page that they use y(t). That is deliberate and documented, so left for the Unit 2 review to decide.
