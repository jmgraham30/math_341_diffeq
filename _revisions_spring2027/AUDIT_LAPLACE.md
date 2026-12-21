# Laplace audit (R06.1)

Written 2026-12-21. Read: `notes_06/07/08` (+ slides), `examples_05`, `examples_06`, `review_02`, `solutions_05-07`, tex `Handouts/LaplaceTransforms.tex`, `Handouts/math341_cheatsheet.tex` (Laplace section). Measured against the Fall observations (Q9): students struggled with (1) choosing the partial-fraction form, (2) knowing when and how to apply the shift theorems, (3) writing piecewise functions with Heaviside functions. Planning only; no course file changed.

## 1. Partial fractions

1. **Scattered.** The material is split across Notes 6 ("Types 1-3"), Notes 7 (Example 3.16 by equating coefficients, complex poles again, a three-term cover-up example) and a decision table in the Notes 7 summary. There is no single form-selection guide at the point where students first need it.
2. **The quadratic form is never stated.** "Type 3 complex poles" is presented as a partial-fraction type, but it is completing the square on a *single* quadratic. The general term for an irreducible quadratic factor, (Bs + C)/(s^2 + ps + q), never appears. Mixing up "decompose" and "complete the square" is a plausible source of wrong forms.
3. **Missing cases in the notes:**
   - linear times irreducible quadratic, e.g. 1/(s(s^2+9)) or 1/((s+1)(s^2+4)), the standard forced-oscillator case. In the notes it appears only as a *convolution* example (Notes 8, Ex. 3.24), which leaves with convolution. Elsewhere it appears only in `examples_06` Ex. 2 and `solutions_06`;
   - a repeated linear factor is never worked in the notes (only `examples_06` Ex. 1);
   - a repeated quadratic (s^2+k^2)^2 is worked only through convolution (`examples_06` Ex. 4), although the table has t sin kt and t cos kt.
4. **A risky shortcut.** Notes 7 Ex. 3.19 writes 1/((s^2+1)(s^2+4)) = A/(s^2+1) + B/(s^2+4) with constant numerators and does not say why the s-terms vanish. Students will over-generalize it.
5. **Coefficient methods.** Cover-up and equating coefficients both appear, but nothing says when cover-up stops working (repeated or quadratic factors). The substitute-convenient-values method is not mentioned.
6. **No "write the form only" practice.** The Fall error is in the *form*, yet every example goes straight to the answer.

## 2. Shift theorems

1. **Five names for two properties.** "Shift property", "first shift property" and "first shifting theorem" are all used for e^{at}f(t). "Switching property" and "second shifting theorem" are both used for H(t-a)f(t-a). Notes 6-7 say shift/switching; `examples_06` and `solutions_05-07` say first/second shifting theorem; the handout table labels neither. One pair of names should be used everywhere, including solutions, handout and formula sheets.
2. **Three formulas for the switch, introduced unevenly.** These are H(t-a)f(t-a) <-> e^{-as}F(s), its inverse, and f(t)H(t-a) <-> e^{-as} L[f(t+a)]. The third appears in the Notes 6 table ("see note below") but is explained only in Notes 7, in the middle of an example.
3. **No side-by-side contrast and no decision cue.** Nothing says: "an e^{-as} factor means switching; s replaced by s-a (as in (s+2)^2 or (s+1)^2+4) means the first shift." In the Notes 6 slides, "Shift Property Inverse" sits right next to "Switching Property" with no comparison.
4. **Forward switching gets little attention in Notes 6.** Notes 6 works only the inverse direction (one example). The forward case where g(t) is not written in t-a (rewrite with t+a) appears only in Notes 7 and `examples_05` Ex. 2.
5. **Both properties together are almost never shown.** The one example is Notes 8 Ex. 3.28 (an impulse response). A combined inverse such as e^{-2s}(s+1)/((s+1)^2+4) is a typical exam item and is where confusion peaks.

## 3. Heaviside and piecewise functions

1. **Notes 6 shows only a piecewise-constant example.** Its tip ("coefficients are the differences between adjacent constant values") is true only for constants. The general rule f1 + (f2 - f1)H(t-a) + ... appears first in Notes 7.
2. **No reverse-direction practice.** There is no exercise going from a Heaviside expression back to cases or a sketch, which is how students can check their own work.
3. **A shifted non-constant piece is never worked in Notes 6** (e.g. a ramp starting at t = 2: (t-2)H(t-2) versus tH(t-2)). `examples_05` Ex. 2 and Ex. 16 do it.
4. **Endpoint notation varies** (< versus <=). One sentence saying endpoints do not affect the transform would help.

## 4. Structure (Q21 and convolution removal)

1. **IVPs in Notes 6.** Notes 6 contains the derivative formulas, a full IVP example and an RC discontinuous-forcing IVP. Notes 7 restates and re-proves the derivative formulas. Notes 6's "Five Steps" and Notes 7's "Three-Step Method" carry notes explaining how they relate. Per Q21, all IVP solving moves to Notes 7 and the duplication goes.
2. **The transfer function depends on convolution.** In Notes 8, x = k * f and Ex. 3.27 (impulse response) are derived by convolution. Without convolution, X = K F plus the switching property gives the impulse response H(t-t0)k(t-t0) directly.
3. **Places that need a convolution change:**
   - Notes 6 table row and its "Looking Ahead" paragraph; Notes 6 slides, line 510;
   - Notes 7 "Next" line;
   - Notes 8 sec. 3.3, Goals 1-4 and 8, and the title;
   - Notes 8 slides, including "Key Formulas — Convolution";
   - `examples_06` sec. 3.3 (Ex. 4-6);
   - `review_02` B.6, plus lines in B.8, B.9 (3.3.1) and B.10;
   - `solutions_07` (replaced by D02);
   - the convolution row in `LaplaceTransforms.tex`; the cheat sheet (line 451, sec. "Convolution (§3.4)");
   - Exam 2 and the practice bank (tex).
   Removing these takes out the only notes examples of linear times quadratic and of the repeated quadratic (see 1.3), so replacements are needed.

## 5. Inventory of worked examples by skill (notes + examples + review, approximate)

| Skill | Worked examples now | Gap |
|---|---|---|
| Distinct linear factors | 7+ | none |
| Repeated linear factor | 1 (`examples_06`) | add to notes |
| Single irreducible quadratic (complete the square) | 6+ | none |
| Linear x irreducible quadratic | 2 outside convolution (`examples_06` Ex. 2, `solutions_06`) | add to notes; key exam case |
| Two quadratics / repeated quadratic | 1 (shortcut) / 0 outside convolution | add, with the general form |
| Write the form only (no solving) | 0 | add drills |
| First shift versus switching, contrasted | 0 | add guide and paired examples |
| Both shifts in one inverse | 1 (Notes 8, impulse) | add 2-3 |
| Piecewise to Heaviside, non-constant pieces | 2-3 (Notes 7, `examples_05`) | move earlier; add the reverse direction |

## 6. Other

- The "Relevant Videos" sections go to the videos page (R15); figure colors are covered by F06 (grayscale).
- Fall Exam 2 has no per-problem scores. F07's item analysis can confirm which of the three skills cost the most points.

## 7. Input for R06.2 (structure, to be decided)

- **Notes 6 (transform, properties, inverse; no IVPs):** definition and table; linearity; first shift; Heaviside and piecewise functions (general rule, both directions); switching (both forward forms and the inverse); a "which shift?" guide with paired examples; partial fractions in one place (all form cases, coefficient methods, write-the-form drills); combined inverses.
- **Notes 7 (solving IVPs):** derivative formulas; the three steps; IVPs organized by denominator type; discontinuous forcing; exam-style worked problems; applications with units (R09).
- **Notes 8 (impulses and transfer functions):** delta function and sifting; IVPs with impulses; transfer function and impulse response without convolution.
- **`topics_06_r01`:** convolution, as an additional topic.
- **A one-page "inverse transform toolkit" handout** (form selection, shift decision, Heaviside recipe), reused on the exam formula sheet.
- **Time:** the class time Fall spent on convolution can become a Laplace worked-problems day. That leaves the 2 reserve days (see BACKLOG A, 2026-12-21) for numerics and for eigenvalues/eigenvectors. To be decided in D01.

## 8. Proposed structure (R06.2, for approval; 2026-12-21)

Fall time: convolution took about 1.5 class days. Names: "shift property" and "switching property" everywhere; "first/second shifting theorem" mentioned once (Q35). Exam-style examples carry the R12 label; applications state units (R09).

**Notes 6 — The Laplace Transform: Definition, Properties, and the Inverse** (3 days)
1. Motivation (keep).
2. Definition, with the existing examples plus 2-3 more computed from the definition (topics_details), e.g. a pulse, H(t-a), t e^{at}.
3. Existence (keep, short); linearity and the table.
4. Derivative formulas with proofs (moved in from Notes 7, Q21), and their use to find L[t^n] and L[cosh t] (Logan Ex. 3.12-3.13). No IVPs.
5. Shift property (forward and inverse).
6. Heaviside functions and piecewise functions: the general switch-off/switch-on rule f1 + (f2 - f1)H(t-a) + ..., with constant and non-constant pieces, the endpoint remark, the reverse direction (Heaviside form to cases and sketch), and 4-6 worked examples.
7. Switching property: the inverse form and both forward forms (already in t-a; rewrite with f(t+a)).
8. "Which property?" A side-by-side guide (e^{-as} factor means switching; s-a in place of s means shift), paired examples, and 2-3 inverses that use both.
9. Inverse transform and partial fractions, in one place: a form-selection table (distinct linear; repeated linear; irreducible quadratic (Bs+C)/(s^2+ps+q); repeated quadratic via the table; products of these), completing the square for a single quadratic, coefficient methods (when cover-up works; equating coefficients; convenient values), "write the form only" exercises, and worked examples including linear times quadratic and two quadratics written in the general form.
10. Table and summary. Table changes: drop the convolution row; add 1/(s^2+k^2)^2 <-> (sin kt - kt cos kt)/(2k^3) (checked with sympy) for resonance.

**Notes 7 — Solving Initial Value Problems with Laplace Transforms** (3.5 days)
1. The three-step method; derivative formulas restated as a tool, without proofs (Q21).
2. IVPs organized by the denominator of X(s): distinct real, repeated, complex (complete the square), and linear times quadratic (the forced oscillator, new). Keep the "don't drop the initial conditions" callout.
3. Discontinuous forcing: the RC example moved from Notes 6, Logan Ex. 3.18, 3.19, 3.21, and Remark 3.20.
4. Worked-problems session: exam-style IVPs that combine partial fractions, both properties and piecewise forcing, with an interpretation in context and units (the extra day comes from the time convolution used).
5. SymPy for checking work (keep, short); summary.

**Notes 8 — Impulses and Transfer Functions** (1.5 days)
1. Impulsive sources: momentum motivation, the rectangular impulse, the delta function and sifting, L[delta_a] = e^{-as}.
2. IVPs with impulses: Logan Ex. 3.26, plus one with nonzero initial conditions (from `examples_06` Ex. 7).
3. Transfer function: X = K F; impulse response H(t-t0)k(t-t0) obtained with the switching property (no convolution); Logan Ex. 3.27-3.28; one sentence pointing to `topics_06_r01` for the convolution form.

**`topics_06_r01` — Convolution** (additional topic, not examined): Fall Notes 8 sec. 3.3, `examples_06` Ex. 4-6, `review_02` B.6, and the Fall HW07 problem 1 exercises as optional practice.

**Supporting materials (R06.4-R06.6):** a one-page "inverse transform toolkit" handout in tex `Handouts/` (form selection, which property, the Heaviside rule), reused on the Exam 3 formula sheet; examples, review and solutions pages realigned to the names and structure above.

**Day budget:** 3 + 3.5 + 1.5 = 8 days. This matches the 8 days assumed in `exam_dates_model.py`, and includes one dedicated worked-problems day paid for by the 1.5 days convolution used in Fall. If Fall's Notes 6-7 pace without convolution was already about 8 days, the worked-problems day comes out of the 2 reserve days instead; D01 checks this.
