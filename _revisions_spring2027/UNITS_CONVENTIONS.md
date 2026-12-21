# Units, interpretation and modeling conventions (R09.1) — approved 2026-12-21

Drafted 2026-12-21. These apply to every notes page, slide deck, examples page, lab, homework set and exam written or revised for Spring 2027 (R09.2-R09.7, and the R06, R07, R08 rewrites). Once approved, the checklist in section 7 goes into `_COURSE-NOTES.md` and the CSS in section 6 into `styles.css`. Planning only; no course file changed.

## 1. Writing units and dimensions

- **Units are upright, with a thin space after the number:** `$3\,\mathrm{kg}$`, `$0.2\,\mathrm{min}^{-1}$`, `$9.8\,\mathrm{m/s^2}$`, `$25\,{}^\circ\mathrm{C}$`. Use the slash for compound units (`$\mathrm{kg/s}$`), not negative powers, except for a bare rate (`$\mathrm{min}^{-1}$`). Write units only in plain `\mathrm` (no `siunitx`), so that the same source works in Quarto, MathJax and LaTeX.
- **Dimensions** use the `topics_01` notation: sans-serif `$\mathsf{M}$` (mass), `$\mathsf{L}$` (length), `$\mathsf{T}$` (time), `$\Theta$` (temperature). Square brackets mean "dimension of": `$[k] = \mathsf{T}^{-1}$`. A count (individuals, molecules) or a pure number is **dimensionless**: `$[\,\cdot\,] = 1$`. State its unit in words ("thousands of fish").
- **Abstract equations** (x' = t - x) have no units and say so once ("t and x are dimensionless here"). Every **model** carries units.

## 2. Setting up a model (Q26: phenomenon first)

Every model follows the same order. Notes, examples and homework setups use it, and exam setups are self-contained versions of it.

1. **Phenomenon:** one or two sentences in everyday terms (what changes, and why).
2. **Variables and parameters table:** symbol, meaning, units, dimension.

   | Symbol | Meaning | Units | Dimension |
   |---|---|---|---|
   | $t$ | time since the drug was given | h | $\mathsf{T}$ |
   | $x$ | amount of drug in the body | mg | $\mathsf{M}$ |
   | $k$ | elimination rate constant | $\mathrm{h}^{-1}$ | $\mathsf{T}^{-1}$ |

3. **Equation:** with a one-line reason for each term (for physics, "the recipe": Newton's law, Kirchhoff's law, with at most a page of derivation).
4. **Units check** (box, section 4): each term has the same dimension.
5. **Study the parameters before solving:** what each one controls, its time scale (1/k, sqrt(m/k)), and what a large or small value means.
6. **Solve or analyze.**
7. **Interpret** (box, section 5).

## 3. Non-physics models in every unit (Q26)

Each unit has at least one worked non-physics model, and homework and exams use at least as many non-physics as physics applications.
- Unit 1: population growth, drug elimination, mixing, cooling, a savings or loan balance.
- Unit 2: logistic growth with harvesting (bifurcation), a draining tank (Torricelli); oscillators enter as a recipe.
- Unit 3: a dosing schedule with switched or impulsive input, an RC circuit as a recipe.
- Unit 4: competing species, predator-prey, an epidemic (SIR-type), two-compartment pharmacokinetics.

## 4. The units check box

Website and slides: a custom div with the class `.check-box`, starting with the bold label **Units check.**

```markdown
::: {.check-box}
**Units check.** $[dx/dt] = \mathsf{M}\,\mathsf{T}^{-1}$ and $[kx] = \mathsf{T}^{-1}\cdot\mathsf{M} = \mathsf{M}\,\mathsf{T}^{-1}$, so both sides match.
:::
```

Use it once per model, after the equation is written, and again when a solution formula is found (the exponent of e must be dimensionless; a time scale must have dimension T). In examples pages, the check sits inside the "By Hand" part.

## 5. The interpretation box

A custom div with the class `.interpret-box`, starting with the bold label **What does this mean?**, containing a full sentence with numbers, units and the consequence:

```markdown
::: {.interpret-box}
**What does this mean?** About $6\,\mathrm{h}$ after the dose, the amount of drug has fallen to half, $50\,\mathrm{mg}$; a second dose at that time keeps the level from dropping below $50\,\mathrm{mg}$.
:::
```

**Template sentence:** "At [time with units], [quantity] is about [value with units], so [what that means for the situation]." Report 2-3 significant figures, the same as the data. Interpretation also covers qualitative results: "Solutions starting below 100 fish die out, so harvesting at this rate is unsustainable for small populations."

## 6. Styling (website and slides), grayscale-safe

Both boxes are distinguished by their **label and border style**, not by color (Q31): the check box has a solid left border, the interpretation box a dashed full border, both on a light-gray background with dark text in light and dark themes. CSS (added to `styles.css` and the new `slides.css` on 2026-12-21; each deck's header gains `css: slides.css` when the deck is next edited):

```css
.check-box, .interpret-box {
  color: #1a202c; background-color: #f2f2f2;
  border-radius: 6px; padding: 0.6em 1em; margin: 1em 0;
}
.check-box { border-left: 6px solid #444; }
.interpret-box { border: 2px dashed #444; }
.check-box p:last-child, .interpret-box p:last-child { margin-bottom: 0; }
```

Existing callouts keep their roles (`.callout-important` for definitions, theorems and key formulas; `.callout-tip` for strategies and common mistakes; `.callout-note` for context). The exam-style example label is defined separately (R12.1).

## 7. Plots, homework and exams

- **Plot labels:** every axis of a model plot names the quantity, symbol and unit: "Time $t$ (h)", "Drug amount $x$ (mg)". Abstract equations use the symbol alone. A legend never relies on color alone (line styles and markers, F06).
- **Homework (LaTeX):** each set has a final part headed `\textbf{Interpret in context, with units.}` (R09.7), graded for completion like the rest (Q24). No boxes in LaTeX; the bold label is enough, and it prints in grayscale.
- **Exams:** at least one modeling or interpretation item per exam. Units and interpretation carry explicit points in the solution key's scoring (R05). Setups are self-contained: every symbol and unit is defined in the problem, and no physics background is assumed.
- **Syllabus line (R01):** "No physics background is assumed; models from physics are given as recipes, alongside models from biology, medicine, chemistry and finance."

## 8. Checklist (for `_COURSE-NOTES.md`; used in the R09 spot audit)

For every model in notes, slides and examples:
1. Phenomenon stated first, in plain words.
2. Variables-and-parameters table with units and dimensions.
3. A units check box.
4. Parameters and time scales discussed before solving.
5. An interpretation box with numbers and units.
6. Axes labeled with quantity, symbol and unit.
7. Per unit: at least one non-physics model; physics derivations no longer than a page.
