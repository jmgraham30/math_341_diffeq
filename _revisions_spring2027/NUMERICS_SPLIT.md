# Numerics split design (R07.1) — approved 2026-12-21

Drafted 2026-12-21. Fall `notes_14.qmd` (Logan 6.2-6.3, taught in week 13) becomes two notes: **Part A, `notes_02_r01`** (first-order IVPs, 3 days, Feb 8-10, Exam 1, skill S1.4) and **Part B, `notes_12_r01`** (systems, 1 day, May 3, Exam 4, skill S4.5). Planning only; no course file changed.

## Evidence used

- Fall problem types already in use: Euler by hand for 2 steps with the error against the exact solution (Final Q5a); reading the order of a method from an error table and naming the method (Final Q5b, HW04 problem 2); error ratios and predicting the error for a smaller h (HW04 problem 1); cost versus accuracy, counting function evaluations (HW04 2d).
- `notes_14` Part A has one hand-worked example (Logan Ex. 6.3) and one error table. It has no worked example of the table-reading problems above, no model with units, and a stiffness callout that belongs with systems.
- topics_details asks for "more examples better suited to the problems I want to give for homework and on exams", and for Python in a homework assignment (Lab 2).

## Part A: `notes_02_r01` — "Numerical Methods for First-Order Equations" (3 days)

**Day 1 (Mon Feb 8): Euler's method**
1. Why numerical methods (keep). The goal stated with units: approximate x at times t_n, with a step size h measured in the units of t.
2. Euler from the slope field first (follow the tangent line for a time h), then the rectangle-rule derivation (keep, shortened). Keep the animation if it passes the grayscale check (F06).
3. Worked by hand, in a table with columns n, t_n, X_n, f(t_n, X_n), X_{n+1}:
   - Example A: Logan Ex. 6.3, x' = t - x, 3 steps, compared with the exact solution from Notes 2.
   - Example B (new): a model with units (Newton cooling, or drug elimination x' = -kx + dose rate), 3 steps, with one sentence interpreting the result in context.
4. Euler in about 6 lines of Python, the Lab 2 starting point.

**Day 2 (Tue Feb 9): Error, step size, order**
1. Local versus global error; first order means the error is roughly proportional to h (keep, with an error table regenerated from the exact solution).
2. New worked examples matching the Fall problem types: (a) error ratios when h is halved, and what they say about the order; (b) estimating the order from a table (ratio near 2, 4 or 16, or the log2 of the ratio); (c) predicting the error at a smaller h; (d) choosing h to meet a tolerance, stated in context ("to within 0.1 degree C").
3. Error sources: truncation and roundoff (keep, short). Stability gets one sentence: too large an h can make Euler blow up. Stiffness moves to Part B.

**Day 3 (Wed Feb 10): Better methods and `solve_ivp`**
1. The modified Euler method (Logan's name; also called improved Euler, Heun's method, or RK2) as predictor-corrector, with one step by hand. Name it once with its aliases, as with the Laplace properties (Q35).
2. RK4: the formula, one step worked on the examples page (not in lecture), order 4.
3. Comparison: a solution plot and a log-log error plot for all three methods (keep, regenerated in the grayscale style); cost (evaluations of f per step) versus accuracy.
4. `solve_ivp` as a tool: one short call, with tolerances explained in one paragraph. This is the forward reference that Notes 1-3 figure code points to.
5. Checking a numerical answer: against an exact solution, against the slope field, and by halving h. Link to the numerics app (`viz_numerical`).
6. An exam-style example (R12 label) combining a 2-step Euler computation with an order-from-table question.

**Exam scope for S1.4 (approved):** Euler by hand for up to 3 steps (a scientific calculator is allowed, Q37); at most one modified-Euler step; identify the order from an error table and name the method; predict the error for a new h; interpret a result with units. RK4 is recognized by its order but never computed by hand on an exam.

## Part B: `notes_12_r01` — "Numerical Methods for Systems" (1 day, May 3)

From `notes_14`: Euler, modified Euler and RK4 for systems (one formula slide each); `solve_ivp` for systems with key options; choosing a solver; stiffness (moved here from Part A, with `examples_11` Ex. 2 as the demonstration); Lotka-Volterra and a pendulum simulation checked against the phase-plane analysis in Notes 12. The computational focus is Lab 5. On Exam 4 it appears only as reading Python output (S4.5).

## Examples, app and navigation

- **New `examples_02_r01`** ("Numerical Methods — Worked Examples"): `examples_11` Ex. 1 (all three methods on one IVP, with the hand steps and the error study) and Ex. 3 (logistic harvesting, Euler by hand), plus new examples: a model with units, order from a table, choosing h for a tolerance, and one RK4 step by hand.
- **`examples_11`** keeps Ex. 2 (stiff-like) and Ex. 4-8 (systems), and is retitled "Numerical Methods for Systems — Worked Examples".
- **The numerics app** (`viz_numerical.qmd`, `apps/numerical.html`) stays in the Interactive Apps menu, linked from Part A Day 3 and from Part B.
- **Sidebar and `notes.qmd`:** `notes_02_r01` after `notes_02`; `notes_12_r01` after `notes_12`; Colab table rows for both.

## Decided 2026-12-21: `notes_14` becomes a stub page

`notes_14.qmd`, its slides and its URL are linked from `notes.qmd`, `examples.qmd` and possibly from outside (Brightspace, old links).
- **Recommended:** replace `notes_14.qmd` with a short stub page saying that the content moved to `notes_02_r01` and `notes_12_r01`, with links. Remove it from the sidebar. Old links keep working, and the Fall version stays available in the `fall2026-final` tag. Delete the stub at the summer 2027 renumbering (BL-03).
- Alternative: delete `notes_14` now (old links break).

## Lab 2 (R10, with HW2; outline only)

Implement Euler and modified Euler for a first-order model with units; make an error table and a log-log plot against the exact solution; estimate the order from the slope; compare with `solve_ivp`; answer two interpretation questions in context. Completion-graded (Q24); about 50-60 minutes.

## Knock-on changes

- `notes_02`, `notes_03`: add a comment where figure code uses `solve_ivp` (R07.5). No prose change.
- The Fall HW04 numerics problems move into HW2 (the D02.1 source list).
- PracticeBank `u1s5`: re-tag to S1.4 (R07.7).
