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

## Unit 2 (Notes 3 bifurcations, 3.5, 3.6, 4, 5; Examples 3, 4; slides)

Notes 3 (bifurcation part) was covered with Unit 1. Notes 3.5 and 3.6 (new this cycle) were checked line by line and are correct: the bucket numbers (k = 0.1 means a hole 1/443 of the area), all four existence/uniqueness examples, both exam-style problems; the oscillator parameters, the nondimensionalization, the RLC and drug-model damping ratios.

### Fixed

- **Notes 4, Example 4:** "the largest swing is sqrt(1 + 1.5^2) = 1.8 cm" is the starting height of the envelope, not a displacement the mass reaches; the largest displacement is about 1.24 cm, at t = 0.26 s. Corrected.
- Notes 4 (and slides): the amplitude-phase form gave phi = arctan(C2/C1), which is wrong when C1 < 0; now defined by cos(phi) = C1/A, sin(phi) = C2/A. An orphaned "where omega_d is..." line after the damping table was moved before the sentence it belongs to.
- **Notes 5, Example 1 (x'' + x = sec t):** the note claimed the t sin t term makes the amplitude grow linearly and that "undetermined coefficients never produces this kind of growth". Both are wrong: the solution only lives on -pi/2 < t < pi/2, where it stays bounded, and undetermined coefficients produces t sin t at resonance (Notes 4, Example 8). Rewritten in notes and slides; the summary table row too.
- Notes 5: broken sentence in the derivation ("whose determinant ... If this is non-zero") now names the Wronskian properly.
- **Examples 3, Example 1:** "C1 = 0 is obtainable by choosing y(0) = 0, y'(0) = 2" is false (that gives C1 = 2/5, C2 = -2/5); C1 = 0 needs y'(0) = -2 y(0). Corrected.
- Examples 3, Example 8: "in physical systems even small sustained forces at the natural frequency can produce unbounded oscillations" contradicted the page's own interpretation box; now says this is true of the undamped model, while real systems have some damping.
- Examples 4: headings "Rational forcing: sec t" and "Rational forcing: 1/t^2" (the forcing there is 3; the variable coefficient is 2/t^2) renamed; "non-elementary forms" (sec t, ln t are elementary) reworded.

### Checked and correct

All worked numbers in Notes 4 (drug-by-mouth peak 334 mg at 2.0 h, every undetermined-coefficients example, the exam-style problems), Notes 5 (all four variation-of-parameters examples, including the Euler equation by substitution; the amplitude table 0.33/1.25/0.19 m; the resonance peak sqrt(23) and 0.51 m), Examples 3 and 4 (every constant).

### For the instructor

- **examples_05_initial.qmd** is an orphan: the same title as examples_05.qmd, not linked anywhere, but Quarto still renders it into the public site. It looks like an earlier draft of the Laplace examples page. Remove it, or add it to the render exclusions?
- Examples 3 and 4 use y(t) (stated in a note at the top of each page). With Notes 1 now in x(t), these are the main places students see y. Converting them is mechanical; worth it only if you want one notation everywhere.
- Additional topics for Units 1-2 (topics_01-05, 10) are left for a separate pass at the end, since they are not examined.

## Unit 3 (Notes 6, 7, 8, 9; Examples 5, 6, 7; slides)

The Laplace notes (rewritten this cycle, R06) and Notes 9 (rewritten, R08) are in very good shape: every worked transform, inverse transform, partial-fraction decomposition, IVP and exam-style answer was rechecked and is correct (including the pump, drug-infusion, switched-force, sine-hump, square-pulse, impulse and two-pill problems in Notes 6-8, and every matrix product, inverse, Cramer's-rule solution, equilibrium and eigenpair in Notes 9). Examples 5 and 7 also check out; Example 6's IVP answers were verified with SymPy.

Housekeeping: the orphan examples_05_initial.qmd was moved to `_revisions_spring2027/moved_content/` and its rendered output and freeze files were taken out of the repo (8f9d16f); the files themselves sit in the untracked `_to_delete/examples_05_initial/` folder for you to delete.

### Fixed

- **Examples 6, Example 5** (x'' + pi^2 x = delta(t-1) + delta(t-2)): the note said the second impulse arrives "exactly one period later"; the period is 2, so it arrives half a period later, when the velocity is -1 and the kick of +1 stops the mass. Explanation corrected, and the heading "Repeated impulses and resonance" changed to "... and cancellation" (the example shows the opposite of resonance).

### For the instructor

Nothing to decide for Unit 3.

## Unit 4 (Notes 10, 11, 12, 12.5, 13; Examples 8, 9, 10, 11; slides)

Notes 10, 11 and 12.5 (all revised this cycle) are correct throughout: every general solution, constant, check, classification and exam-style answer was rechecked, and the printed numbers in Notes 12.5 (error ratios, tolerance study, stiff-solver step counts) match a fresh render. Notes 14 is the "moved" stub and is fine.

### Fixed

- **Notes 13, Lotka-Volterra conserved quantity:** the separated differential form had the wrong sign, (-c + dx)/x dx **+** (a - by)/y dy = 0; it is **minus**. (The resulting H = dx - c ln x + by - a ln y was already right, so the error was only in the intermediate line.)
- Notes 13: the two van der Pol video headings said "The Nonlinear Pendulum and Limit Cycles"; the videos are about the van der Pol oscillator. Renamed.
- **Notes 12:** four references to "Chapter 1" and "Chapter 4" (the textbook's numbering) now point to the course notes (Notes 3, Notes 10-11).
- Notes 11: typo "Phase Portaits" in a heading.
- **Examples 8:** two headings misclassified their systems. Example 2, A = [[2, 3], [1, 4]] (eigenvalues 1 and 5), was labelled "Saddle Point" though the text correctly calls it an unstable node; Example 3, A = [[-1, 4], [1, -4]] (eigenvalues 0 and -5, a line of equilibria), was also labelled "Saddle Point". Both headings corrected.
- **Examples 9, Example 4(b):** wrote x* = A^{-1}b and then computed A^{-1}(1, -1), which is -A^{-1}b (b = (-1, 1)). Now written x* = -A^{-1}b = A^{-1}(1, -1).
- **Examples 10, Example 2** (competition with parameter k): the problem asks to classify the first-quadrant equilibria for k = 1, 2, 3, but only the interior one was classified, and the interpretation said coexistence fails "for k >= 2". Added the boundary equilibria ((0,0) unstable node; (2,0) saddle; (0, 3/2) saddle for k = 1, stable node for k = 2, 3) and corrected the threshold: coexistence is lost once k > 4/3, after which species y wins.

### For the instructor

- The "Relevant Videos" sections at the bottom of Notes 2-13 still embed the videos. The videos page now exists, so R15.7 (replace each with a one-line pointer to the videos page) can go ahead whenever you like.

## Additional topics (topics_01 to topics_12, including 6.5 Convolution and 11.5 Nonhomogeneous systems)

These pages are not examined, so the bar was "correct and not misleading" rather than exam alignment. Worked algebra was rechecked by hand and against the pages' own SymPy output; every edited page renders cleanly.

### Fixed: errors in mathematics or code

- **Nonhomogeneous systems (11.5), Example 3** (x' = [[2,-1],[1,0]]x + (e^t, 0)): the by-hand work had Phi^{-1} = e^{-2t} adj(M) instead of e^{-t} adj(M), which led to a wrong particular solution (-2-2t, 1-2t). The page's own SymPy cell printed the correct answer, so the page contradicted itself. Redone: x_p = (t + t^2/2, t^2/2) e^t, with a check line. The callout claiming "no e^t factor" was rewritten: lambda = 1 is a repeated eigenvalue, so x_p picks up t^2 e^t.
- **Power series (topics_07), Example 2:** the closed form of the series was stated as a0/(3-t)^2; it is 9a0/(3-t)^2 (the series has value a0 at t = 0). The figure code had the same factor-of-9 error, so the "exact" curve sat 9 times too low and the error plot could not converge. Text and code fixed. Also: stray "C" in the exponents t^{2kC+1} and t^{3kC+1}; "three-term recurrence" (it is a two-term recurrence stepping by 3); the Legendre discussion said "the entire series truncates" (only the series with the parity of N does); the closing callout said Legendre, Hermite and Laguerre polynomials have "no elementary-function solutions" (they are polynomials). Ratio-test formula now says "when this limit exists".
- **Convolution (6.5), Example 6:** a leftover self-correction ("... wait, let's redo carefully.") with wrong partial-fraction coefficients was removed. Example 5 now calls the transfer function K(s), k(t), matching Notes 8, instead of H(s), h(t) (H is the Heaviside function elsewhere).
- **Bessel (topics_09):** the series for Y_0 had gamma outside the J_0 factor; it is (ln(x/2) + gamma) J_0(x). The indicial-equation cases said J_nu and J_{-nu} are independent only when 2nu is not a non-negative integer; the right condition is nu not an integer (half-integers have no logarithm). Hydrogen-atom claims replaced (its radial equation gives Laguerre functions, not Bessel). Bessel's dates now read 1817 (Kepler's equation) and 1824 (systematic study); "orthogonality" removed from his timeline row.
- **RLC and DC motor (topics_06):** the Q-factor table said Q = 1/sqrt(2) is "critical-ish" and that a resonance peak appears for Q > 1/2. Critical damping is Q = 1/2; the capacitor-voltage peak appears for Q > 1/sqrt(2); the current amplitude always peaks at omega_0. Table rebuilt with that note. The first-order motor approximation ("J_eff = J/(1 + K_bK_T/bR_a) and similar") is now written out: J omega' + (b + K_bK_T/R_a) omega = (K_T/R_a) V, time constant J R_a/(bR_a + K_bK_T). The Laplace callout said transforms are "covered in advanced courses"; they are Notes 6-8.
- **Thermodynamics (topics_11):** the combined convection-radiation equation was said to have no closed form "not even an implicit one"; it is separable, so an implicit solution exists but needs the roots of a quartic. The piston-cylinder callout's claim about the effective polytropic exponent did not match the figure (gas starting at 500 K above a 300 K wall cools faster than adiabatic and is pulled to T_env); callout and caption rewritten. The integrating factor for (POLY) is now given in closed form. "From the course catalog description" removed.
- **Hodgkin-Huxley (topics_12):** the membrane time constant was said to be "one to two orders of magnitude slower than the spike"; with the resting gate values, g_tot is about 0.68 mS/cm^2 and tau_m is about 1.5 ms, the same as the spike. The table's "4th / 2nd" order became "4- / 2-dimensional".
- **Fluids (topics_10):** the opening sentence had no verb; "Euler vs RK4" (the code compares Euler to solve_ivp's RK45) renamed; the drag comparison called both velocity curves "S-shaped" (neither is) and was rewritten; the three-way analogy table paired fluid height and voltage with mechanical displacement, which mixed two analogies (now height/voltage/spring force and volume/charge/displacement); "the DC motor" removed from a list of underdamped examples.
- **Spring-mass (topics_05):** amplitude-phase phi = arctan(C2/C1) now carries the quadrant condition; gamma_m was called the "damping ratio per unit mass" (it is the damping rate; the damping ratio is zeta); the pendulum-clock-on-a-tilted-wall remark (not true and not about springs) was removed.
- **topics_01 to topics_04** (from the first pass): the time scale 1/omega_0 was called the period; the forced-response phase now has its quadrant rule; a broken callout in topics_02 (stray "Important" and "Show the code" lines); topics_02 Example 2's boxed solution now notes it is for x0 > 0; topics_03 states omega = 2 in the SHO IVP; topics_04's history and Picard-proof attributions and the maximal-interval statement were corrected.
- **"Chapter 3" references** in topics_06, 10, 11, 11.5 and 12 (several meant the systems material, which is Chapter 4 in Logan) now point to the course notes (Notes 5, 9-13, 12.5).

### For the instructor

- **topics_02** hotlinks a Britannica photo of the spotted lanternfly (cdn.britannica.com). That is someone else's copyrighted image served from their CDN; it could vanish or be objected to. Consider a Wikimedia Commons image with a CC licence and credit line, or your own photo.
- **topics_05** line 37 says the page corresponds to "Section 2.1" of Logan; I could not check the edition's section numbering.
- Every topic page still has a "Relevant Videos" section with embeds (same R15.7 question as the notes).
