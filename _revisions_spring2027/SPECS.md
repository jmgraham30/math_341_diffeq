# Revision specs

**Blueprint:** the instructor's `math_341_diffeq_tex/topics_details.md` (2026-12-01) lists the Spring 2027 topics in order with where each note must change. Its requests are R13 below and are folded into R06-R09; D01 builds the day-by-day map from it.

Paths are relative to the repo named in brackets: **[web]** = `math_341_diffeq`, **[tex]** = `math_341_diffeq_tex`. "Fall files" are the current Fall 2026 versions.
Task IDs (R07.2 etc.) match `tracker.csv`. Decisions referenced (Qn) are in `DECISIONS.md`.

---

## F: Foundations (before any revision)

**F01 Snapshot and branch.** Tag both repos `fall2026-final` after Dec 19; create `spring2027-revisions` in the web repo (tex repo stays on `main`, Q33); decide how the Fall site is archived (PLAN section 8). *Accept:* tags pushed; Fall site still reachable; branches exist.

**F02 Handoff notes `_COURSE-NOTES.md` [web].** Model on `math_114_calc_I/_COURSE-NOTES.md`: scope, pedagogy rules (what stays), repo layout, style conventions (boxes, palette, fences, alt text), tooling quirks (conda `diffeq_py`, Quarto, how `_site` is deployed, what `course_materials/` is), open items. This lets any later session (yours or Claude's) start from conventions rather than guesswork. *Accept:* a collaborator can add a note page without asking questions.

**F03 Fall retrospective.** Fill BACKLOG section A through the semester; a 1-page summary of what to change per unit by Dec 28.

**F04 Resolve decisions** Q1-Q16 in DECISIONS.md (at least Q1-Q8 before P1).

**F05 Canonical source for LaTeX** (Q11): done; the LaTeX repo is canonical and the `course_materials/` copy was deleted.

**F06 Grayscale-safe output (Q31) [both].** Create (a) a shared matplotlib style module for notes, slides, labs and exam figures (line-style and marker cycler, direct-label helper, gray-safe colormaps, hatch for fills), (b) LaTeX settings for print builds (black links, bordered boxes), (c) `check_grayscale.py` that converts each compiled PDF (and any figure folder) to grayscale PNG previews (for example with `pdftoppm -gray`) for your visual check and reports risky constructs in the sources (`\textcolor`, `\color`, `colorlinks` with colored output, light-colored plot colors, color-only legends). Fall figures (for example `Exams/Fall2026/*/Figures/exam1fig.jpg`, exam slope-field figures) are regenerated in the new style where reused. *Accept:* style module documented in `_COURSE-NOTES.md`; check script runs on a Fall exam and flags known color uses; a regenerated slope-field figure is distinguishable in grayscale.

**F07 Post-semester review [both].** Separate from F03 (which captures your own observations now): F07 works through evidence that arrives later. (a) Course evaluations, especially comments, when released; (b) exam item analysis from Fall scores (which problems/skills were missed, timing); (c) homework and lab data; (d) feedback from instructors of downstream courses, if any; (e) an AI-tools policy for labs and homework (feeds R10.11 syllabus text). Each finding is promoted to a task with a slot, assigned to a later unit's just-in-time window, or parked in BACKLOG for the next cycle. Findings that arrive after the scope freeze (F08) can still shape Units 2-4 content, but do not add new revisions. *Accept:* as in tracker `verify`.

**F08 Scope freeze, Fri Jan 22 [both].** After this date no new revision is promoted from BACKLOG for Spring 2027; only error fixes and the content of already-planned tasks change. Before freezing, check the tracker against the release deadlines (PLAN section 7) and defer or drop anything that does not fit. Record the freeze in the DECISIONS log. *Accept:* as in tracker `verify`.

---

## R01 Update syllabus for Spring 2027 (online and LaTeX)

*Goal:* a Spring 2027 syllabus consistent in both formats, with all dates, weights, policies and new sections correct.
*Fall files:* [web] `index.qmd` (title "MATH 341 / Fall 2026"; instructor info, materials, outcomes table, policies, grading, assignments, weekly schedule table, important dates table, university statements); [tex] `Syllabus/MATH341Fall2026.tex` (schedule table around line 291).
*Work:*
1. R01.1 [web] Update `index.qmd` (decided: office hours Tue 10-11 and 1-2, Wed 10-11, LSC 319A; class MTWF 9:00-9:50, LSC 329; same textbook; Brightspace; add a **Quick Reference** callout after the instructor block, modeled on MATH 114's `.callout-note title="Quick Reference"`, with class, office hours, contact, textbook, grade weights, exam dates, homework policy (decided: collected on Fridays), attendance/A&P bonus, and a link to an at-a-glance PDF if produced): subtitle/term; important dates (Spring 2027: classes begin Jan 27, add/drop, spring and Easter breaks, mid-semester grades, withdrawal, last class, final window); office hours; room/time; three exams to four (R03); grading section (Q3); Attendance section replaced by the A&P policy (R11); add Skills section (R04); add computing/labs section (R10); update "Exams" text for four exams and remove corrections/bonus references (R11); delete the whole "Write Your Own Exam Problems" section (decided, Q5); update calculator policy if it changes; replace the weekly schedule table with a pointer to the new calendar page (R02) or generate it from `calendar.yml` (preferred, one source of truth); update the numerics and linear algebra topics.
2. R01.2 [tex] Create `Syllabus/MATH341Spring2027.tex` from the Fall file and mirror R01.1 exactly (diff the two for drift).
3. R01.3 one-page "At a glance" PDF, as in `math_114_tex/Syllabi/Spring_2027/MATH114_AtAGlance_Spring2027.tex`.
4. Remove stale: "Fall 2026", "Three in-class exams", weights, dates (use `scan_stale.sh`).
*New files:* [tex] `Syllabus/MATH341Spring2027.tex`, optional `MATH341_AtAGlance_Spring2027.tex`.
*Accept:* qmd and tex say the same thing (dates, weights, policies); every external link resolves; PDF compiles; scan finds no Fall 2026 strings in Spring files.
*Order:* last in P2 (needs R02, R03.2, R04, R10.11, R11.2).

## R02 Course calendar like MATH 114's

*Goal:* a day-by-day calendar page with PDF and `.ics`, generated from one YAML file, with exam days fixed and flex days as buffer, so snow days can be handled by one edit and one rebuild.
*Model:* [114] `calendar.qmd`, `_calendar-body.md` (generated), `schedule/calendar.yml`, `schedule/build_calendar.py` (516 lines; outputs HTML body, `.ics`, a `.tex` calendar and optionally PDF), `downloads/MATH114_Spring2027_Calendar.{pdf,ics}`, `_homework_problems.md` and `schedule/_brightspace_homework.md` (homework problem lists feeding the calendar); [114 tex] `Calendar/Spring_2027/MATH114_Calendar_Spring2027.tex`; navbar entry `calendar.qmd` in `_quarto.yml`.
*Work:*
1. R02.1 Copy `schedule/` tooling into [web]; adapt course name, URLs, meeting pattern (decided: Mon/Tue/Wed/Fri 9:00-9:50, LSC 329; 114's file has 08:00-08:50), room, first/last day, breaks, `date_notes`, link patterns (341 uses `notes_NN`, `examples_NN` and slides `notes_NN_slides`, not `slides/NN-N-*.qmd`), and homework-list format (341 homework is `HWnn` with Logan problem numbers).
2. R02.2 Write `calendar.yml` segments from `SEQUENCE.md` (D01): one segment per exam; exam dates are decided (Feb 17, Mar 16, Apr 13, May 7) and can still be changed with one edit and a rebuild, content items in teaching order, flex items as cushions. Build; resolve every WARNING (content spilling past an exam means the unit map is too ambitious).
3. R02.3 Add `calendar.qmd`, navbar entry, downloads; build PDF; place the `.tex` calendar in [tex] `Calendar/Spring_2027/`. Test the `.ics` import in Google/Apple/Outlook.
4. Keep `build_calendar.py` as the single source of the schedule table used in the syllabus (R01.1).
5. R02.4 (Q32) Extend the builder to write a week-level date line ("Week of Feb 8") into every `notes_*.qmd` and `notes_*_slides.qmd`, replacing `date: today`; two-week sections show the first week plus a continuation note; files not on the calendar warn; add the check to the verify routine; rerun after any calendar change (and in the render routine before `quarto render`).
*New files:* [web] `calendar.qmd`, `_calendar-body.md` (generated), `schedule/calendar.yml`, `schedule/build_calendar.py`, `downloads/MATH341_Spring2027_Calendar.{pdf,ics}`; [tex] `Calendar/Spring_2027/MATH341_Calendar_Spring2027.tex`.
*Modified:* `_quarto.yml` (navbar), `index.qmd` (schedule section).
*Accept:* build prints no WARNING; every exam on its date; spring/Easter breaks excluded; each class day links to existing notes pages; `.ics` imports with correct times; "cancel a day" rehearsal moves content correctly.
*Depends:* Q1, Q2, D01.

## R03 Four exams

*Goal:* four in-class exams plus a cumulative final, with coverage maps and weights. Exam dates are decided (Q2, 2026-12-01): Wed Feb 17, Tue Mar 16, Tue Apr 13, Fri May 7; they intentionally differ from MATH 114's.
*Weights decided 2026-11-30 (Q3):* exams 20/20/15/10 best-first (65%), final 20%, homework 10% (labs are required parts of homework sets), DE model project 5%. Attendance and participation is extra credit only.
*Work:* R03.1 coverage map per exam and, once the day-by-day draft exists, record the exam dates (inside `SEQUENCE.md`, derived from D01); R03.2 grading policy text and weights (Q3) for R01; R03.3 update exam-related policy text (make-up policy, calculator policy, review days, mid-semester grade statement as in 114's syllabus); R03.4 final-exam statement (cumulative; weighting of units).
*Fall files affected:* `index.qmd` ("Three in-class exams ... 25%, 20%, 15%"), tex syllabus, every Exam-3 reference found by the scan (exam3 files, `PracticeBank/make_*`, `exam3_drills.tex`, `practice_bank*.tex`, `timed_sets.tex`).
*Accept:* all documents say four exams with identical dates and weights; no leftover "Exam 3 is the last midterm" language; practice-bank generators no longer assume three exams.

## R04 "Important skills to get out of class" (syllabus section)

*Goal:* a short, concrete list of what a student should be able to do after the course and after each unit, written for students.
*Work:*
1. R04.1 Draft: 6-8 course-level skills (e.g. translate a situation into a DE and state units; solve/classify standard first- and second-order equations; use Laplace transforms; use eigen-analysis for linear systems; analyze nonlinear systems qualitatively via equilibria, nullclines and linearization; approximate solutions numerically and judge error; interpret results in context with units; use Python to explore and check) plus 3-5 skills per unit, each with an ID (S1.1, S2.3 ...). The existing outcomes table (Table 1) has four outcomes; the skills list is finer-grained and more actionable than that.
2. R04.2 Insert as a syllabus section in [web] `index.qmd` and [tex] syllabus; add a short "skills for this exam" block to each study guide.
3. Use the IDs as tags in the exam blueprint (R05.1), homework and the practice bank so that skills trace to assessment.
*Accept:* every exam item and lab maps to at least one skill ID; every skill is assessed somewhere; wording is student-facing (verbs, not topics).
*Depends:* D01.

## R05 New exams and exam materials

*Goal:* Exam 1-4 and the final, each with the full kit, built reproducibly and verified.
*Fall layout [tex]:* `Exams/Fall2026/Exam0{1,2,3}/` (exam, `_SOLUTIONS`, `examNsolutions`, `examNstudyguide`, `formula_sheetN`), `Exam02/..._Corrections.tex`, `Final/` (exam, solutions, study guide, `final_exam_format`, formula sheets), plus `PracticeBank/` (`uXsY_problems/solutions/answers.tex`, `unitN_coverage.tex`, `times.json`, `tools/*.py`: `make_bank`, `make_final_guide`, `make_practice_finals`, `make_timed_sets`, `tag_times`, `items`), top-level `practice_bank*.tex`, `practice_finals.tex`, `timed_sets.tex`, `exam3_drills.tex`. Web: `review_01-03.qmd`, `reviews.qmd`. Exams compile with LuaLaTeX via `latexmkrc`; preamble is inline in each exam.
*MATH 114 model:* `Exams/Spring_2027/{Exam01..04,ExamFinal}`, `build_exams.py`, `verify_exams.py` (computational check of answers), `make_exam_figs.py`, `Styles/exam.sty`, formula sheets in `downloads/`.
*Work:*
0. Q26: exam setups are self-contained, terms defined, answerable from the equation; at least half of application items non-physics.
0a. Exam length (Fall observation 2026-12-14: exams, especially Exam 2, were too long for 50 minutes): beyond going to four exams, R05.1 sets a timing rule (proposal: the instructor's solve time is about one third of the period or less; confirm against `times.json` estimates and a timed pass) and each exam kit records an estimated total time.
0b. Q29: each problem carries a private LaTeX comment tag (problem type, skill IDs, points, estimated time); never printed or shown to students; `exam_tags.py` extracts a CSV and checks coverage and leakage.
1. R05.1 Blueprint (in `SEQUENCE.md`): for each exam list skills (R04 IDs), point values, item types (computation, interpretation in context with units (R09), qualitative/graph reading, Python-output reading for lab skills).
2. R05.2 Tooling: build the 114-style cover (`\examtitle`, `\scoretable`, joke box; Q25) and decide between extending `PracticeBank/tools` and porting 114's `build_exams.py`/`verify_exams.py`; create `Exams/Spring2027/` structure; shared `exam.sty` if adopted (BL-09).
3. R05.3-R05.6 Each exam: exam, solutions (verified by sympy/numpy), study guide (skills list), formula sheet, website review page (collapsible answers, as in 114), no bonus items (Q5); cover sheet per Q25 (114-style title block, score table, printed joke, no cartoon); no feedback-questionnaire page (Q25d). Ready 14 days before the date (PLAN section 7).
4. R05.7 Final: cumulative exam, solutions, study guide, formula sheet(s), format sheet.
5. R05.8 Practice bank: re-tag items to the new unit map; regenerate bank, timed sets, practice finals; retire `exam3_drills`.
6. Optional: alternate/make-up forms (BL-04).
*New files:* everything under [tex] `Exams/Spring2027/`; [web] `review_04.qmd`; new `PracticeBank` items for numerics, linear algebra, units and interpretation.
*Accept:* every PDF checked in grayscale (Q31, F06); every problem tagged (Q29) and no tag text visible in any student-facing output; each exam solvable in the time limit (timed pass by you or `times.json` estimate); all answers machine-verified; every skill assessed at least once across the semester; no item depends on material taught after the exam; kit PDFs compile.
*Depends:* R04.1, D01; each exam also depends on its unit's content tasks.

## R06 Revise the Laplace transform notes and slides

*Fall files:* [web] `notes_06.qmd` (definition, transforms from the definition, linearity, existence, inverse), `notes_07.qmd` (three-step method, derivative formulas, partial fractions, completing the square, piecewise forcing), `notes_08.qmd` (convolution, impulsive sources, transfer function), each with `_slides.qmd`; `examples_05.qmd`, `examples_05_initial.qmd`, `examples_06.qmd`; `solutions_05-07.qmd`; `review_02.qmd`; `python_scripts/notes_scripts/notes_0{6,7,8}.py` (derived, gitignored); `topics_*` references; [tex] `Handouts/LaplaceTransforms.tex`, `Handouts/math341_cheatsheet.tex`, `PracticeBank/u2*` (Laplace unit), Fall HW05-HW08 and HW11.
*Work:* R06.1 audit with your observations (Q9) and list concrete defects; R06.2 choose the new structure and update the unit map; R06.3 rewrite Notes 6-8 and slides once, also applying R09 conventions (units of `s`, interpretation of transfer functions) and Lab hooks; R06.4 examples and solutions; R06.5 handout, cheat sheet, review page; R06.6 homework and practice items.
*Decided 2026-11-30:* convolution leaves the core sequence and becomes an additional topic. R06.7: create `topics_06_r01.qmd` (your suggested name; it sits beside `topics_06`, RLC circuits and filters, which is where transfer functions and convolution connect) (convolution definition, convolution theorem, solving with arbitrary forcing as an integral; the material now in `notes_08`); trim `notes_08` and its slides to impulsive sources and the transfer function (both stay in core, Q9a decided); express the transfer function and impulse response without convolution (as a product in the s-domain and as the inverse transform of K(s)); remove convolution items from core homework, practice-bank set u2s3, the review page and the formula sheet, or label them 'additional topic, not examined'; note it in the calendar and study guides. Fall used convolution on Exam 2 (Problem 6), so Spring exams must not.
*Accept:* every theorem used in an example is stated before it; each example includes the full workflow and an interpretation sentence; sympy verifies each transform pair and solution; slides contain only definitions, results, recipes, figures (match 341's existing slide style).
*Blocked on:* Q9 (your input).

## R07 Numerical methods for first-order IVPs right after separation of variables

*Fall situation:* `notes_14.qmd` (and slides, `examples_11.qmd`, `viz_numerical.qmd`, `apps/numerical.html`) holds Euler, modified Euler (RK2), RK4, convergence plots, stiffness, then numerical methods for systems and `scipy.integrate.solve_ivp`. `notes_02.qmd` (slope fields, separable, linear) already calls `solve_ivp` for plots before any numerics are taught.
*Work:*
1. R07.1 Split design (**decided: split**; **placement decided 2026-11-30**: after first-order linear equations (textbook 1.4) and before stability/phase-line analysis (1.5); new file `notes_02_r01` between notes 2 and 3; `notes_02` is not split): Part A (first-order IVP methods: Euler, improved Euler/RK2, RK4, local vs global error, order, step-size choice, comparison with exact solution from the separable case, checking against slope fields) goes after separable equations; Part B (systems, `solve_ivp`, stiffness) stays with nonlinear systems/phase portraits. Decide where linear first-order equations fall relative to Part A.
2. R07.2 Create the new Part A note (new file, e.g. `notes_02_r01.qmd`, descriptive title) and slides; trim `notes_14.qmd` to Part B. Apply R09 (units of step size `h`, interpret error in context).
3. R07.3 Slides for both parts.
4. R07.4 Split `examples_11.qmd`; reposition the interactive numerical-methods page/app in navigation.
5. R07.5 `notes_02` (which comes before the new numerics note) already calls `solve_ivp` to draw solution curves; keep it as a labeled black box with a forward reference to `notes_02_r01`, and check `notes_03` onward so no method is used before it is taught.
6. R07.6 Part B placement and refresh.
7. R07.7 Homework and practice items; Lab 2 (R10).
8. R07.8 Sidebar, `notes.qmd` index and Colab table.
*Textbook:* Part A = Logan section 6.2 (first-order IVP methods); Part B = section 6.3 (systems) with `solve_ivp` and stiffness. The Fall syllabus puts them in week 13.
*Accept:* no forward reference to a method before it is taught; all code runs; error table and convergence plot regenerated; Euler hand-computation exercises (3 steps) exist for exam use; links and sidebar updated; calendar items updated.
*Depends:* D01, R09.1.

## R08 Better notes on linear algebra for linear systems

*Fall assets:* [web] `topics_08.qmd` (Linear Algebra for Applications), `examples_07.qmd` (matrices, systems, eigenvalues), `examples_08.qmd` (solving systems), `notes_09.qmd`-`notes_11.qmd` (systems, eigenvalue problem, phase plane), `math341_cheatsheet.qmd`, `glossary.qmd`; [tex] `Handouts/linear_algebra_2d.tex`.
*Work:* R08.1 scope (Q10) and prerequisite map; R08.2 rewrite `notes_09` and its slides (optional split into `notes_08_r01` if it grows too long) so it carries the self-contained 2x2 linear algebra, written around what phase portraits need: matrices as maps, eigenvectors as invariant lines, determinant/trace, eigenvalue classification, complex and repeated eigenvalues, change of basis/diagonalization for decoupling; R08.3 examples and exercises with verified answers; R08.4 extend/replace the 2D handout; R08.5 reconcile `topics_08` (merge or retire) and update `notes_09-11` cross-references; R08.6 homework and practice items; a readiness quiz (BL-01) if time.
*Accept:* every linear-algebra fact used in Notes 9-11 is proved or stated earlier; consistent notation across notes, handout and cheat sheet; each concept has a geometric picture and a NumPy check; prerequisites explicit.

## R09 Modeling, interpretation in context, units and dimensional analysis

*Fall assets:* `topics_01.qmd` (Dimensional Analysis and Non-Dimensionalization), applications in `topics_05, 06, 10, 11, 12`, notes with applications (`notes_01`, `notes_13`), `de_model_project.qmd` and [tex] `ModelProject/MATH341_DEModelProject.tex` (unchanged except Spring 2027 dates, per Q14).
*Work:*
1. R09.1 Conventions (do first; everything else uses them): a units-check step and a "What does this mean?" interpretation step as boxes in `styles.css` (analogous to MATH 114's `.def-box`, `.recipe-box`, `.error-box`), notation for dimensions, a template sentence for stating results with units, plot-label rule (axes carry units), colorblind-safe palette as in 114.
2. R09.2-R09.5 A pass over each unit's notes, slides and examples (done together with R06/R07/R08 edits to the same files, see PLAN section 6): every model gets variable definitions with units, parameters with units, a dimensional consistency check, and an interpretation sentence; rates and time scales emphasized.
3. R09.6 Promote the essentials of `topics_01` (dimensions, units, consistency, scaling idea) into Notes 1 as a short core section; keep non-dimensionalization as a topic.
4. R09.7 Homework and exam templates: each HW has a required "interpret in context, with units" part; each exam has at least one modeling/interpretation item; rubric line for units and interpretation on exams (homework is graded for completion, Q24).
5. R09.8 dropped: the DE model project stays the same (Q14).
*Accept:* a checklist in `_COURSE-NOTES.md`; spot audit: pick any 5 examples at random, each has units, a consistency check and an interpretation; exams and HW carry the rubric line.

## R10 Colab notebooks students must use

*Fall situation:* auto-exported notebooks exist for notes, examples, topics and reviews (Colab links point at `_site/*.ipynb`; tables in `notes.qmd`, `reviews.qmd` and others); interactive HTML apps in `apps/` (slope field, phase plane, numerical, oscillator, Lorenz); `py_tutorial.qmd`; conda env `diffeq_py` (Python 3.14.x pins in the README). None of this is *required* of students today.
*Decided 2026-11-30:* labs are required inside homework sets, specified in each assignment (no separate lab grade category). *Proposed labs (6), each ~50-60 minutes, graded as part of the homework:* L1 slope fields and solution curves (Unit 1); L2 numerical methods for first-order IVPs (Euler/RK2/RK4, error vs step size, order) (Unit 1); L3 second-order equations, oscillators, resonance (Unit 2); L4 linear systems: eigen-analysis and phase portraits (Unit 3-4); L5 nonlinear systems: nullclines, Jacobian, linearization, phase portraits (Unit 4); L6 model project lab or Laplace with SymPy (optional/enrichment, decide). Each lab ends with a written interpretation with units (R09).
*Decided 2026-11-30 (Q12):* submit the notebook as a PDF with outputs plus the `.ipynb` to the LMS; graded for completion as part of the homework set (amended 2026-12-19, Q24; was a correctness rubric); no resubmission (removed 2026-12-19); fallback to local conda or `apps/` tools.
*Work:* R10.1 architecture (Q13 open; Q12 decided); R10.2 notebook template (title cell with learning goals and skill IDs, setup cell, `Save a copy` instruction, labeled sections, self-check cells, interpretation prompt, completion checklist cell); R10.3-R10.8 build each lab; R10.9 student guide page (`labs.qmd`: how to open, save, run, submit, troubleshoot, offline fallback) and navbar; R10.10 private answer keys outside the public repo; R10.11 syllabus text for the computing requirement and AI use in labs; R10.12 fresh-Colab test of every lab (clean runtime, Run all), plus accessibility check (alt text for plots, colorblind-safe colors).
*New files:* [web] `notebooks/lab01...lab06.ipynb`, `notebooks/_template.ipynb`, `labs.qmd`; private keys elsewhere.
*Accept:* every lab runs to completion in a fresh Colab with no installs beyond `pip` lines in the first cell; each lab has a clear deliverable and completion checklist; students can open from a single URL pattern; fallback documented.

## R11 Attendance and participation as the only extra credit

*Fall situation:* syllabus Attendance section is a plain expectation statement (no grade). Extra credit exists in other forms: Exam 2 corrections (cap 20 points), exam bonus items, write-your-own-problems.
*Model:* MATH 114 syllabus section "Attendance and Participation" (weekly 100-point scoring, two free absences, participation defined broadly, tracking offered) in `math_114_tex/Syllabi/Spring_2027/MATH114_Syllabus_Spring2027.tex` and `index.qmd` of the 114 site.
*Decided 2026-11-30 (Q4):* bonus up to +3 percentage points on the final average; MATH 114's weekly scoring (week starts at 100, two free absences, broad definition of participation) scaled to +3; added before rounding, capped at 100; running record available to students.
*Work:* R11.1 design (Q4 decided; Q5 is decided: no corrections, no write-your-own-problems, no bonus items); R11.2 policy text in qmd and tex (deliberate language: "the only opportunity for extra credit"); R11.3 remove other mechanisms: do not carry over `Exam02_Corrections.tex` or any "Bonus" items to Spring exams; add a line to the exam-writing checklist; R11.4 tracking tool (roster sheet or LMS).
*Accept:* policy states size, scoring, tracking, and that it is the only extra credit; no Spring document mentions corrections-for-points or bonus questions; scan clean.

---

## R12 Exam-aligned worked examples and problems in lecture (new, from student feedback)

*Goal:* every class day has planned worked examples and in-class problems at the difficulty, format and style of the exams, so that students see what exam problems look like while the material is being taught.
*Why:* Fall 2026 student feedback (BACKLOG, 2026-11-30).
*Work:*
1. R12.1 Standard: for each skill ID (R04.1) define what an exam-style problem looks like (length, time budget, what is shown, units/interpretation part per R09, calculator-free or not). Use the Fall exams and `PracticeBank/times.json` timing data as the baseline.
*Format (decided 2026-12-01, applied sparingly):* slides carry definitions, recipes, figures and visual or modeling examples in full; only selected hand-skill examples are posed on the slide with the Exam-style marker and solved live; the long-form notes keep every full solution and the code; labs take over code-writing. Pilot first on `notes_02_r01` and one Laplace note, then review after Unit 1 (R12.7) before extending.
2. R12.2-R12.5 Per unit, add exam-style worked examples to the existing slides (`notes_NN_slides.qmd`) and long-form notes (`notes_NN.qmd`), for every class day: 2-4 problems each with a full solution verified by computation, labeled with the standard 'Exam-style' marker, skill ID and estimated time. Reuse and adapt `examples_NN.qmd` and the practice bank rather than starting from zero; actual exam items stay secret until used. These edits are batched with the R06/R07/R08/R09 edits to the same files (PLAN section 6), so each note and deck is opened once.
3. R12.6 Feed back: after each exam, record which in-class problems best predicted exam performance (BACKLOG).
*New files:* none required; a CSS marker for exam-style examples in `styles.css` and `slides.css`-equivalent (if the decks have one). Calendar items can link to the relevant slides.
*Accept:* each class day has exam-style examples in its slides and notes; each skill ID has at least two in-class problems before the exam that assesses it; solutions verified by sympy/numpy.
*Depends:* R04.1, D01, R05.1. Overlaps with R05 (exam blueprint) and R09 (interpretation items): one tagging scheme serves all three.

---

## R13 Content changes from `topics_details.md` (new)

| Change | File(s) | Task |
|---|---|---|
| Introduction: independent/dependent variables vs parameters; start the running units and dimensional-analysis thread; first-order applications only | `notes_01` (+slides), `topics_01` | R13.1 |
| Move Newton/Euler-Lagrange (second-order applications) to before second-order theory; Hamilton's equations and interacting populations to before systems | `notes_01` to `notes_03_r02`; `notes_01` to `notes_09` rewrite | R13.1, R13.4, R08.2 |
| More separable examples, especially IVPs | `notes_02` | R13.2 |
| Numerical methods Part A with examples fit for homework and exams (HW04's first two problems; Fall Exam 1); Python in a lab | new `notes_02_r01` | R07.2 |
| Existence and uniqueness (empty bucket, Torricelli, only the continuity-of-df/dx case; Lipschitz stays in `topics_04`) | new `notes_03_r01` | R13.3 |
| Second-order motivation: derive SHO and damped HO; dimensional analysis and nondimensionalization of damped HO; oscillator tool | new `notes_03_r02` | R13.4 |
| Notation reminder (second derivative, linear/nonlinear) | `notes_04` | R13.5 |
| Laplace restructuring: remove 6/7 overlap; move derivative-property proofs to Notes 6; **all IVP solving by Laplace entirely in Notes 7 (the Notes 6 example moves there)**; 2-3 more definition examples; many Heaviside piecewise examples; convolution out to `topics_06_r01`; no convolution in homework or exams | `notes_06`-`notes_08` | R06.3, R06.7 |
| Linear systems: rewrite Notes 9 with motivation, notation, self-contained 2x2 linear algebra, units/nondimensionalization of systems; cut elimination | `notes_09` | R08.2 |
| Phase plane: derive trace-determinant classification; add the figure from `Handouts/trace_determinant_plane.tex` | `notes_11` | R13.6 |
| Nonlinear: population-model motivation; numerical methods Part B, computational focus | `notes_12`, new `notes_12_r01` (decided) | R13.7, R07.6 |
| New additional topic: exact equations, placed after the Bernoulli topic (name `topics_02_r01` proposed); update `topics.qmd` and the Additional Topics sidebar | new `topics_02_r01`, `topics.qmd`, `_quarto.yml` | R13.9 |
| Retire `notes_14` once its content has moved | `notes_14` | R13.8 |

Python/lab hooks named in the draft: slope fields (Lab 1), numerical methods Part A (Lab 2), phase plane (linear systems lab), numerical methods Part B and phase portraits (nonlinear lab), plus the oscillator tool in the second-order unit.

---

## R15 Videos page with timestamps (new, 2026-12-14)

*Goal:* replace the 'Relevant Videos' sections at the end of the long-form notes (14 files embed iframes) with one public `videos.qmd` page modeled on MATH 114's page (https://math114calculus1.netlify.app/videos): short intro (free, third-party, supplementary; lecture takes precedence), table by textbook section and skill with source, title, runtime and link, and timestamped 'Key moments' lists for the longest or most useful videos.
*Decided (Q28):* adopt the 114 format; keep an embedded video only where one is clearly the best single resource (Notes 1's 3Blue1Brown video is the candidate, instructor to confirm); everywhere else a notes page gets a one-line pointer ('Another explanation: see Videos, section X').
*Work:* R15.1 inventory the existing videos from the 14 notes files and design the page (organized by section and R04 skill; per-video note on notation differences or parts to skip); R15.2 create `videos.qmd` from the inventory and add navigation; R15.3-R15.6 find new videos where the revised topics need them (numerical methods, linear algebra, Laplace under the new split, trace-determinant) and add verified key-moment timestamps for each unit just before its exam kit; R15.7 as each notes file is revised (R13, R09, R06, R07, R08) replace its video section with the pointer (touch each file once; this is a checklist item inside those tasks, with a final sweep here); R15.8 link-rot check added to the verify routine (links resolve; run before the semester and at midterm).
*Cautions:* timestamps from automatic transcripts are approximate; verify by watching and label the page 'approximate'. Third-party notation and topic order differ from the course (flag per video).
*Depends:* D01 (topic order), R04.1 (skills); coordinated with R14 (key examples link to the videos page).
*Files:* create `videos.qmd`; modify `_quarto.yml` (navbar or Resources menu), `notes_01.qmd` ... `notes_14.qmd`, slides if they list videos.
*Accept:* every course skill has at least one video or an explicit 'none'; every key-moment link opens at the stated time within a few seconds; no notes page except the decided ones embeds an iframe; site builds.

## R14 Key examples pages (new, 2026-12-14)

*Goal:* four public pages (one per exam block) that index the existing worked examples by skill, so students can find the best examples when studying or doing problems; each page has a printable PDF.
*Decided (Q27):* public; an index over existing examples, not a second set of examples; printable PDF per page; the number of examples per skill is flexible (usually one straightforward and one more complicated, but more or fewer where the skill needs it).
*Entry format (one per R04 skill):* textbook section; the result or formula restated in one to three lines; Example A (straightforward) and Example B (more complicated), each a link to a heading anchor in `examples_NN.qmd` (or to a new short example only where nothing fits); an optional 'watch for' line for the common mistake.
*Work:* R14.1 design and data schema; R14.2 generator script (`build_key_examples.py`: data file to four qmd pages and four PDFs, plus an anchor-link check); R14.3-R14.6 write each unit page just before its exam kit; R14.7 navigation (navbar or sidebar entry, links from the syllabus Quick Reference, study guides and review pages); R14.8 link and skill-coverage check (every exam skill has at least one key example; no broken anchors).
*Depends:* R04.1 (skills list), D01, and the revised examples pages (R12.2-R12.5) so anchors are stable.
*Files:* (R14, also see R15 for the videos page) create `key_examples_01.qmd` ... `key_examples_04.qmd`, `key_examples.yml` (data), `key_examples.qmd` (index), `build_key_examples.py`, PDFs under `downloads/` (MATH 114 pattern); modify `_quarto.yml`, `index.qmd`, `examples.qmd`.
*Accept:* every skill listed in the syllabus appears; all links resolve; PDFs legible in grayscale (Q31); PDFs print on one to three pages per unit page; examples shown are exam-style and verified; no private answer-key material.
*Risks:* students pattern-match instead of understanding (keep restated results and watch-for lines); anchors break when examples pages are revised (generator checks).

## D: Derived work forced by the above

| ID | Task | Notes |
|---|---|---|
| D01 | **Course sequence v2** (`SEQUENCE.md`): section-by-section unit map, exam coverage, skills mapping, forward-reference audit | Feeds R02-R08; the pivotal artifact |
| D02 | Homework resequencing (problems written out in full, Q30; textbook exercises become a supplementary list): 11 sets, due Fridays Feb 5, 12, 19, 26, Mar 12, 19, Apr 2, 9, 16, 23, 30 (map in `topics_details.md` and DECISIONS); `Homework/Spring2027/HWnn`, each with units/interpretation part and lab pointers; problem lists for the calendar | Fall HW01-HW13 as starting material |
| D03 | Solutions pages: `solutions_01-10`, `select_solutions`, `select_hw_solutions` re-synced with new numbering; keep selected answers only | |
| D04 | Reviews: `review_01-03` become `review_01-04`; update `reviews.qmd` and its Colab table | Aligned with 4 exams |
| D05 | Cheat sheet and glossary: `math341_cheatsheet.qmd`, `Handouts/math341_cheatsheet.tex`, `glossary.qmd` | Units, linear algebra, numerics terms |
| D06 | Global Spring 2027 string sweep with `scan_stale.sh` | Final gate |
| D07 | Navigation and index pass: `_quarto.yml` sidebars, `notes.qmd`, `examples.qmd`, `topics.qmd`, Colab tables | One pass, after content tasks |
| D08 | Environment: reconcile README/`diffeq_py_environment.yml` (Python 3.14.x pins) with Colab's versions; document both paths | |
| D09 | LMS setup: gradebook categories, lab dropboxes, attendance, calendar upload; confirm final-exam date when posted | Q15 |
| D10 | Full QA: `quarto render` clean; link check; all tex compile; all notebooks run in fresh Colab; `.ics` import test | Before release |
| D11 | Release: merge the web repo's `spring2027-revisions` to `main`, re-render `_site`, deploy, verify live | |
| D12 | Mid-semester and final retrospective; triage backlog | |
