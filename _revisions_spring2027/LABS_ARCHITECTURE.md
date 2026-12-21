# Labs: architecture (R10.1) — draft for approval

Drafted 2026-12-21. Already decided: labs are required parts of homework sets, completion-graded, no resubmission (Q12, Q24); hand-authored notebooks in `notebooks/` of the public web repo, opened in Colab from GitHub, keys kept private (Q13). This note fixes the remaining details. Planning only; no course file changed.

## 1. Which labs

| File | Lab | With | Assigned / due | Skills |
|---|---|---|---|---|
| `notebooks/lab01_slope_fields.ipynb` | Slope fields and solution curves | HW1 | Feb 1 / Feb 5 | S1.2, S1.3 |
| `notebooks/lab02_numerical_methods.ipynb` | Euler, modified Euler, RK4; error and order; `solve_ivp` | HW2 | Feb 8 / Feb 12 | S1.4 |
| `notebooks/lab03_oscillators.ipynb` | Oscillators, damping, resonance | HW4 (optional) | Mar 8 / Mar 12 | S2.4, S2.5 |
| `notebooks/lab04_linear_systems.ipynb` | Eigenvalues and phase portraits of linear systems | HW9 | Apr 23 / Apr 30 | S4.1, S4.2 |
| `notebooks/lab05_nonlinear_systems.ipynb` | Nullclines, linearization, phase portraits, simulation | HW10 | Apr 30 / May 5 | S4.3-S4.5 |

- **Required: Labs 1, 2, 4, 5** (the homework plan, Q36). **Lab 3 is optional enrichment:** built only if time allows after Unit 1, and not graded. The number is kept so that file names stay stable.
- **Proposed: drop Lab 6** (model-project lab or Laplace with SymPy) from Spring 2027 and park it in the backlog. Four required labs already fill the homework sets that have room.
- **Lab 5's due date:** assigned Fri Apr 30 and due Wed May 5 gives three class days, which is tight for a 50-60 minute lab. Option: open it on Wed Apr 28, with the linearization material already taught, so students have a full week.

## 2. Repository layout and links

- **Folder:** `notebooks/` in the web repo, holding `_template.ipynb` and `labNN_<topic>.ipynb`. No answers in these files.
- **Quarto must not render or execute them.** Add an exclusion to `_quarto.yml` (`project: render:` with `"!notebooks/"`), and check after the first render that no `notebooks/*.html` appears in `_site/`.
- **Colab link pattern:** `https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/notebooks/<file>.ipynb`, shown as an "Open in Colab" badge on `labs.qmd`, in the homework set, and on the calendar row of the day the lab is assigned.
- **Before the release (Jan 25), use the branch for testing:** `.../blob/spring2027-revisions/notebooks/<file>.ipynb`. Links to `main` work only once the branch is merged (D11.1). Each later lab must be merged to `main` before it is assigned (with that unit's release, PLAN section 7).
- **Answer keys:** in the private tex repo, `Labs/Keys/labNN_<topic>_key.ipynb` (Q29 confirmed the tex repo is private), never in the web repo.

## 3. Lab template (`_template.ipynb`, built in R10.2)

1. **Title cell:** lab number and title, the skill IDs, the homework set it belongs to, the due date, and about 50-60 minutes.
2. **Before you start:** "File > Save a copy in Drive" (otherwise work is lost), then "Runtime > Run all" once to check that the setup works.
3. **Setup cell:** imports (numpy, scipy, matplotlib, sympy only; all are preinstalled in Colab, so there is no `pip`). Grayscale-safe plot settings are written inline (line styles and markers, F06), because a Colab copy cannot import files from the repo.
4. **Parts 1-3:** each is a short explanation, code to run or complete (cells marked `# YOUR CODE HERE`), and a self-check cell that prints "OK" or a hint (for example, comparing with a known exact value).
5. **Interpret in context, with units:** markdown cells for 1-3 written answers (R09).
6. **Completion checklist:** what must be visible before submitting (every code cell run with outputs showing, every plot labeled with units, every written answer filled in, names of collaborators).
7. **Submit:** download the `.ipynb` (File > Download) and a PDF with outputs (File > Print > Save as PDF), and upload both to the Brightspace assignment for that homework set.

Style: follows UNITS_CONVENTIONS.md (units, axis labels) and the grayscale rule. Plots get alt-text-like captions in markdown.

## 4. Grading and integrity

- **Graded for completion** within the homework set (Q24). Complete means the checklist is met; outputs and written answers must be present. No resubmission.
- **AI use:** follows the syllabus AI policy. A lab-specific sentence (R10.11) is decided with the AI-tools policy in the post-semester review (F07); proposed: "You may ask an AI tool to explain an error message or a Python command; the code and the written interpretation must be your own."

## 5. Fallbacks

- **No Google account, or Colab is down:** run the same notebook locally in the conda environment `diffeq_py` (README instructions), or on a campus lab computer; submit the same two files.
- **Exploring only:** the interactive apps (slope field, numerics, phase plane) help with intuition but do not replace the lab's code.
- **Python versions:** labs use only standard calls that work in both Colab (currently Python 3.12) and the local environment (Python 3.14). Every lab is tested with "Run all" in a fresh Colab runtime before it is assigned (R10.12).

## 6. Student guide (`labs.qmd`, R10.9)

A short page in the navbar (Resources menu, or its own "Labs" entry) with: how to open a lab and save a copy, how to run and restart, how to submit (with screenshots), troubleshooting (runtime disconnected, cells out of order, kernel restart), the fallbacks, and a table of the labs with Colab badges and due dates.
