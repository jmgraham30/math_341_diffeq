# Decisions: open questions and decision log

Each open question blocks the tasks listed. "Rec." is my recommendation; the decision is yours. When you decide, change Status to `decided`, fill in **Decision**, and add the date.
Facts below about the current course come from the Fall 2026 syllabus (`index.qmd`) and the MATH 114 Spring 2027 files.

## Gating questions (resolve first)

### Q1. What is MATH 341's Spring 2027 meeting pattern, time and room?
Status: **decided 2026-11-30** | Was blocking: R02.1, R02.2, D01, R03.1
MATH 341 meets Mon/Tue/Wed/Fri 9:00-9:50 a.m. in LSC 329, the same days as MATH 114 (which meets 8:00-8:50 in the same room). First day Wed Jan 27, last day Fri May 14 (same university calendar).
Decision: MTWF, 9:00-9:50 a.m., LSC 329.

### Q2. Exam dates for the four exams
Status: **decided 2026-12-01 (Plan A)** | Was blocking: R03.1, R02.2, R05.*, R01.1
Decision: Exam 1 **Wed Feb 17**, Exam 2 **Tue Mar 16**, Exam 3 **Tue Apr 13**, Exam 4 **Fri May 7**, each preceded by a review day (Tue Feb 16, Mon Mar 15, Mon Apr 12, Wed May 5). Gaps 27, 28, 24 calendar days. These do not need to match MATH 114's dates (whose Spring dates have since changed to Feb 17, Mar 24, Apr 16, May 7). Final exam date still to be posted.
Assumptions to confirm: (a) no exams in the last week of classes in Spring, as in the Fall syllabus, so Exam 4 must be on or before Fri May 7; (b) the per-topic class-day estimates in `exam_dates_model.py` (my estimates from Fall pacing) are close to reality. If Unit 1 runs long, the first fallback is Exam 1 on Fri Feb 19, which moves later dates by a day or two; rebuild with the calendar tool.

### Q3. Grading weights for four exams, labs, project, homework, final
Status: **decided 2026-11-30** | Was blocking: R03.2, R01.1, R10.11, D09
Decided: the four exams use MATH 114's weights, best-first: **20% / 20% / 15% / 10% = 65%** of the course grade (best exam 20, second best 20, third best 15, weakest 10).
Consequence: 65 points of exams leave 35 for everything else. Fall 2026 had homework 10, project 5 and final 25 on top of exams worth 60, so those cannot all carry over (65 + 10 + 5 + 25 = 105). MATH 114 uses final 20, homework 10, attendance/participation 5 (here A&P is extra credit instead, Q4, so its 5 points are free).
Still to decide: split the remaining 35 among final, homework, labs and the DE model project.

| Option | Final | Homework | Labs | Project | Total with exams (65) |
|---|---|---|---|---|---|
| A (matches 114's final; labs inside homework) | 20 | 10 (includes labs) | in HW | 5 | 100 |
| B (labs a visible category) | 20 | 5 | 5 | 5 | 100 |
| C (labs visible; project folded into labs) | 20 | 10 | 5 | in labs | 100 |
| D (keep a heavier final) | 25 | 5 | 5 | in labs/none | 100 (project dropped or folded) |

Rec.: B or A. B makes the lab requirement enforceable and visible (requirement #10: students are *required* to use the notebooks) at the cost of halving the homework weight; A keeps Fall's homework weight and requires labs by making them a mandatory part of each homework set. With a 65% exam block, a 20% final matches MATH 114 and keeps total exam weight at 85%.
Decision: Option A. Exams 20/20/15/10 best-first (65%); final exam 20%; homework 10%, with the lab(s) required inside homework sets (which lab, if any, goes with which assignment is specified in each assignment); DE model project 5%. Total 100%. Attendance and participation is extra credit only (Q4).

### Q4. What exactly is the attendance and participation "extra credit"?
Status: **decided 2026-11-30 (scheme details to be drafted in R11.1)** | Was blocking: R11.1-R11.4, R01.1
Requirement: A&P is the one and only extra credit. Decide:
1. Size: bonus of up to +2, +3 or +5 percentage points on the final course average (Rec.: +3).
2. How it is earned: MATH 114's weekly scheme (each week starts at 100, deductions for unexcused absences and lateness, two free absences, participation includes working in-class problems and asking/answering questions) scaled to the bonus. This is a ready-made template in `math_114_tex/Syllabi/Spring_2027/MATH114_Syllabus_Spring2027.tex` (section "Attendance and Participation").
3. Can the bonus lift a grade across a boundary, or is it added after rounding? (Rec.: added before rounding, capped at 100 for the overall average.)
4. How it is tracked and shown to students (Rec.: running record in the LMS or a shared sheet; students can ask to see it).
Decision: adopt the recommendations. (1) Bonus of up to +3 percentage points on the final course average. (2) Earned through MATH 114's weekly scheme (each week starts at 100, two free absences, participation defined broadly), scaled so a perfect record earns +3. (3) Added before rounding, with the overall average capped at 100. (4) Tracked in a running record the student can see on request. R11.1 turns this into exact syllabus language and a tracking sheet.

### Q5. What happens to Fall's other extra-credit mechanisms?
Status: **decided 2026-11-30** | Was blocking: R11.3, R05.*, R01.1
Fall 2026 has: (a) optional Exam 2 corrections for back points, capped at 20 points (`Exams/Fall2026/Exam02/MATH341Fall2026Exam02_Corrections.tex`); (b) bonus items on exams (e.g. Exam 1 "Bonus 10 pts"); (c) the "Write Your Own Exam Problems" section in the syllabus.
Decision: (a) no corrections sheet in Spring 2027; the hope is that four exams reduce the need for one. (c) The 'Write Your Own Exam Problems' section is removed from the syllabus (qmd and tex), and it no longer feeds attendance and participation. (b) Exam bonus items are not carried over, following from the rule that attendance and participation is the only extra credit (R11); say so if you want to keep any.

### Q6. Notes numbering after moving numerics: rename files, or keep filenames and retitle?
Status: **decided 2026-11-30** | Blocks: R07.2, D07 
Notes titles are the generic "Notes N", and filenames `notes_NN.qmd` are referenced by slides, python scripts, solutions, the Colab table, sidebar, calendar and review pages.
(Unrelated to numbering: you have decided to split `notes_14` in two, Part A early and Part B with nonlinear systems; see R07.1.)
Option 1: renumber all files (clean but touches ~60 files and invalidates old links and Colab URLs).
Option 2 (adopted; inserted sections use the pattern `notes_NN_rMM`, e.g. `notes_02_r01` between notes 2 and 3): keep filenames; change titles and sidebar order; give each note a descriptive title (e.g. "Notes 3: Numerical Methods for First-Order IVPs"); new material gets new filenames (`notes_02_r01`, `notes_08_r01`).
Rec.: Option 2 for Spring 2027; revisit a clean renumbering in summer 2027 (task in BACKLOG).
Decision: Option 2: keep `notes_NN.qmd` filenames, retitle notes descriptively (e.g. "Notes 3: Numerical Methods for First-Order IVPs"), change sidebar order, and give new material new filenames (`notes_02_r01`, `notes_08_r01`). Clean renumbering is deferred to summer 2027 (BL-03).

### Q7. Where do the exam boundaries fall (the real unit map) and what are the exam dates?
Status: **decided 2026-12-01 (Plan A), subject to the D01 day-by-day refinement**
Decision: Exam 1: Notes 1-2, numerics Part A (`notes_02_r01`), Notes 3 (phase line, bifurcation). Exam 2: existence and uniqueness (`notes_03_r01`), second-order motivation (`notes_03_r02`), Notes 4-5. Exam 3: Notes 6-8 (Laplace, impulses, transfer function) and Notes 9 (systems motivation, self-contained 2x2 linear algebra). Exam 4: Notes 10-11 (eigenproblem, solving systems, phase plane), Notes 12 (nonlinear) with `notes_12_r01` (numerics Part B), Notes 13 (applications). Final: cumulative.

Amended 2026-12-21 (D01, instructor accepted): bifurcation moves to the first class after Exam 1. Exam 1 = Notes 1-2, numerics A (`notes_02_r01`), Notes 3 phase lines and stability. Exam 2 = bifurcation (end of Notes 3), existence and uniqueness, second-order motivation, Notes 4-5. Exams 3 and 4 unchanged. Day-by-day map in SEQUENCE.md.
### Q8. Laplace before or after linear systems?
Status: **decided 2026-11-30**
Decision: Laplace stays before linear systems, as in Fall.

## Revision-specific questions

### Q17. How are exam-style examples built into lecture? (R12)
Status: **decided 2026-11-30; details decided 2026-12-21 (EXAM_STYLE.md)**
Student feedback (Fall 2026): more lecture examples and problems similar to exam problems.
Decision: unlike MATH 114, MATH 341 keeps worked examples in the slides and in the long-form notes. The exam-style examples therefore go into those existing documents (and `examples_NN.qmd`), not into a separate in-class page.
Refined 2026-12-01: mixed approach, applied sparingly (see decision log). Remaining detail (not blocking): to keep decks usable, mark exam-style examples with a consistent label (e.g. an 'Exam-style' tag or box with skill ID and time estimate), and consider a 'your turn' problem after selected examples with the solution on the next slide or collapsed in the notes.

### Q9. What is wrong with the current Laplace sections? (R06)
Status: **decided 2026-12-19 (observations received)** | Was blocking: R06.2-R06.6
Decided so far: convolution moves out of the core Laplace sequence to an additional topic (new `topics_06_r01.qmd`, your suggested name; see R06.7). Convolution appears in Fall notes 6, 7 and 8, `examples_06`, `review_02`, `solutions_07`, the cheat sheets, Exam 2, HW07 and the practice bank (u2s3), so removal has to be systematic. Q9a decided 2026-11-30: impulses (delta function) and the transfer function stay in the core Laplace unit. Still needed: your Fall observations on what else to change in Notes 6-8 (BACKLOG section A).
I have not read the notes closely enough to say what to change, and the best evidence is your Fall teaching experience. Please capture, in BACKLOG.md under "Fall 2026 observations", for each of Notes 6, 7, 8: what confused students, what you skipped or improvised, what exam errors recurred, what you wish the notes did. Candidate directions to react to: transform-table-first presentation; a clearer treatment of the shifting theorems and piecewise (Heaviside) forcing; fewer proof-like detours; partial fraction practice as a reusable skill; tie Laplace back to second-order models and transfer functions; trim convolution/delta to what is examined.

Fall observations (2026-12-19): students struggled to (1) choose the correct partial-fraction form, (2) know when and how to apply the shift theorems, (3) write piecewise functions with Heaviside functions.
Decision: the R06 rewrite targets those three skills: partial fractions as a reusable skill with a form-selection guide (distinct linear, repeated, irreducible quadratic factors) and practice; a 'which shift, when' decision guide (first shift: multiplication by e^{at} / shift in s; second shift: Heaviside factor / e^{-as}) with paired worked examples; a recipe for writing piecewise functions as Heaviside combinations (switch on, switch off) with practice in both directions. Exam-style examples (R12) and the Unit 3 key examples (R14) cover all three. Convolution out of the core and impulses and the transfer function kept are unchanged (Q9a).
### Q10. Linear algebra scope for R08
Status: **decided 2026-12-01 (from `topics_details.md`)**
Decision: 2x2 only, taught inside a rewrite of Notes 9: matrix and matrix-vector multiplication, inverses, trace, determinants, solving linear systems by Cramer's rule and matrix inversion, linear independence (determinant condition), eigenvalues and eigenvectors. The method of elimination is cut. No 3x3 extension or matrix exponential is planned. Open follow-up: if the rewritten Notes 9 becomes too long, split the linear algebra into `notes_08_r01`.

### Q18. File name and position of numerical methods for systems (Part B)
Status: **decided 2026-12-01** | Blocks: R07.6, R13.8
Your draft says `notes_13_r01`, which sits after Notes 13 (the applications: predator-prey, competing species, SIR). But your topic order puts numerical methods before phase portraits and applications, and Notes 12 contains both linearization and phase portraits. The nearest sound position is between Notes 12 and 13, i.e. `notes_12_r01`. Alternatively split Notes 12 or accept numerics after the applications.
Decision: `notes_12_r01`, between Notes 12 and Notes 13; computational focus.

### Q19. Where do stiff equations and `solve_ivp` go?
Status: **decided 2026-12-01** | Blocks: R07.2, R07.6
In `notes_14` the section on stiff equations comes before Section 6.3 (systems), so it falls in the first half. Options: a short remark in `notes_02_r01`, or move it with systems to `notes_12_r01` (Rec.: the latter, since stiffness is better motivated by systems with several time scales, and `solve_ivp` solver choice is already there).
Decision: Stiff equations go with numerical methods for systems in `notes_12_r01` (with `solve_ivp` solver choice). `notes_02_r01` covers only the basic first-order methods.

### Q20. Where do interacting-population models first appear?
Status: **decided 2026-12-01** | Blocks: R13.7, R08.2
`topics_details.md` puts 'interacting populations' with the motivation for systems (before Notes 9) and also says to add population-model content to the nonlinear motivation (Notes 12). Probably linear/compartmental or coupled linear models early, nonlinear (Lotka-Volterra style) models later; confirm so the two do not duplicate.
Decision: Interacting populations first appear as the intro/motivation to linear systems (rewritten Notes 9): general two-species form x'=f(x,y), y'=g(x,y), specialized to a linear (e.g. compartmental) case. Nonlinear population models (Lotka-Volterra, competition) return as the motivation in Notes 12 and the applications in Notes 13.

### Q21. Complete the Laplace 'Solving Initial Value Problems' entry
Status: **decided 2026-12-01** | Blocks: R06.3
The paragraph in `topics_details.md` under 'Solving Initial Value Problems' is unfinished ('which should be postponed to This is well-handled in Notes 7. Need to make sure that Notes 7'). Please say what should move where.
Decision: All Laplace IVP solving lives entirely in Notes 7. The IVP example currently in Notes 6 moves to Notes 7. Notes 6 covers definition, basic properties (with the derivative-property proofs moved in from Notes 7) and the inverse transform; Notes 7 carries the three-step method and its examples.

### Q22. Friday collection versus exam timing (HW3, HW6, HW9 fall after exams)
Status: **decided 2026-12-19** | Was blocking: D02.1-D02.4, R03.3
With Friday collection and the decided exam dates, three sets fall just after an exam and cover content that the exam also covers: HW3 (Fri Feb 19; phase line and bifurcation, Exam 1 is Feb 17), HW6 (Fri Mar 19; Exam 2 is Mar 16, and Laplace has only just begun), HW9 (Fri Apr 16; Exam 3 is Apr 13). Options: (a) keep them and treat them as post-exam consolidation graded for completion; (b) fold that content into the previous Friday's set and collect nothing after the exam; (c) allow a non-Friday due date in exam weeks (for example the Monday before the exam). 
Rec.: (b) for HW3 (move phase-line problems into a Feb 12 set or practice problems) and keep light sets where content is new (HW6).
Decision: Recommendation accepted. HW3's phase-line and bifurcation problems fold into the set due Fri Feb 12 (or become practice problems), so nothing is collected on Fri Feb 19 after Exam 1. HW6 (Fri Mar 19) stays as a light set on the new Laplace material. HW9 (Fri Apr 16) stays: its content (eigenvalue problem, solving linear systems) is Unit 4 material, not on Exam 3. Consequence: 10 graded sets instead of 11; D02 settles the numbering and checks that the Feb 12 set (which also holds Lab 2) is not too long.

Superseded in part 2026-12-21 by Q36: phase lines are taught Feb 12-15, so they become ungraded practice before Exam 1 rather than part of the Feb 12 set; the set numbering and due dates are now those in Q36.
### Q23. Which unassigned Logan material is in scope for Spring?
Status: **decided 2026-12-19** | Was blocking: D02.3-D02.4, R05, R13
Fall assigned no homework from: 4.6 nonhomogeneous systems (a Fall examples page `examples_09` covers it), 5.2 nonlinear mechanics, 5.4 advanced techniques (periodic orbits), 5.5 bifurcations, 2.4.1 Cauchy-Euler, 2.5-2.6 (starred). `topics_details.md` does not list them. Confirm they stay out of the required sequence (additional topic or not covered).
Decision: They stay out of the required sequence (4.6, 5.2, 5.4, 5.5, 2.4.1, 2.5-2.6). They may appear only as additional topics or extra-time material.

### Q24. Homework format details
Status: **decided 2026-12-19** | Was blocking: D02.1-D02.4
Keep the 'For your amusement' jokes and the history-of-applications essay in each set (about a page per set, a distinctive feature of Fall)? Grade homework for completion (as MATH 114 does) or for correctness? How are labs graded within the set (a fixed fraction of the set, a separate rubric score)?
Decision (partial): keep the jokes and the history-of-applications essays in every set; revise the essays to reduce repetition and to highlight additional applications or extensions. Grading: homework and labs are graded for completion; labs are simply part of the homework set they belong to (no separate lab score).

### Q25. Exam cover sheet and exam bonus items
Status: **decided** 2026-12-02 | Affects: R05, R11
Decision: (a) No cartoon on the MATH 341 exam cover (Fall used a full-page figure, e.g. `Figures/exam1fig.jpg`). (b) The cover follows MATH 114's design: title block (exam name, date, time and points, coverage line), score table, and a joke box (`\examtitle`, `\scoretable`, `\setjoke`, `\jokebox` in 114's `Styles/exam.sty`). Every MATH 341 exam keeps a joke on the cover; 114's box can also be left empty and filled in by hand, but for 341 each exam gets a printed joke. (c) No bonus problems on any Spring exam (confirms Q5; Fall Exam 1 had 'Bonus 10 pts').
(d) Added 2026-12-03: no anonymous exam-feedback questionnaire as the last page of any Spring exam (Fall had an optional one; few students completed it and it wasted paper). Exams end with the last problem.
Joke bank: see `EXAM_JOKES.md` (five jokes supplied 2026-12-14, one per exam and the final).
Open detail: MATH 341 needs a coverage line and a calculator-policy line on the cover (Fall had a calculator policy and instructions); keep them, in 114's layout. Whether to share one `exam.sty` with 114 is BL-09 (decide in R05.2).

### Q26. Keeping the course applied without intimidating non-physics students
Status: **decided** 2026-12-12 (principles; the per-unit application mix is a follow-up in D01) | Affects: R01, R05, R06-R09, D02
Decision (adopt as course-wide conventions):
1. Start each application from a phenomenon students can see, measure or run (apps, notebooks); the equation comes afterward as a description of it.
2. Physics as a recipe, not a derivation: the Newton's-law setup for oscillators gets at most a page; effort goes to what parameters and terms mean. Every physical term is defined in a sentence on first use.
3. Mix in non-physics models in every unit (populations, epidemics, pharmacokinetics, loans and savings, chemical kinetics, mixing and cooling), and present spring-mass and RLC as one equation in two disguises.
4. Treat the model as the object of study: what does each parameter control, what changes as it grows, what are the units; this precedes 'solve it'.
5. Present dimensional analysis as a self-check on one's own work.
6. Exam and homework setups are self-contained (short paragraph, terms defined, answerable from the equation); problems that require building a model from a physical description are rare, labeled, and mostly live in the model project.
7. Say it on day one: a syllabus line (and first-lecture remark) that no physics background is assumed and that students interpret models rather than derive them from first principles.
Follow-up: D01 assigns an application list per unit (target: at least one non-physics application per unit, and at least half of application problems overall non-physics); R05.1 checks exam setups against item 6.

### Q27. Key examples pages
Status: **decided** 2026-12-14 | Affects: R14, R04, R05, R12
Decision: add four public 'key examples' pages (one per exam block), each an index by skill over the existing worked examples (not a second set of examples), with a printable PDF of each page. Each skill entry gives the textbook section, a short restatement of the result or formula, and links to example(s); one straightforward plus one more complicated example is the usual pattern, not a fixed rule. New short examples are written only where no existing example fits. Pages are generated from a data file and checked for broken anchors and skill coverage. See SPECS R14.

### Q28. Videos: embedded in the notes versus a videos page with timestamps
Status: **decided** 2026-12-14 | Affects: R15, R13, R09
Decision: adopt MATH 114's approach. A public `videos.qmd` page (intro, table by section and skill, timestamped Key moments for the most useful videos, labeled approximate) replaces the 'Relevant Videos' sections at the end of the long-form notes. Keep an embedded video only where one is clearly the best single resource (candidate: the 3Blue1Brown video in Notes 1; instructor to confirm); other notes pages get a one-line pointer. Reasons: targeted viewing instead of whole lectures, lighter pages, one place to update when topics are reordered for Spring 2027, and alignment with skills and key examples. See SPECS R15.

### Q29. Private assessment tags in exam LaTeX (problem type and learning objectives)
Status: **decided** 2026-12-14 (tag vocabulary to be defined in R05.1) | Affects: R05, R04, R12
Decision: every Spring 2027 exam problem (and part) carries a LaTeX comment, never printed, that records its problem type and the course learning objectives or skills (R04 IDs) it assesses. The tags are for the instructor's own assessment only: students are not told the problem type, and the tags must not appear in any student-facing output (exam PDFs, solutions handed out, study guides, the website review pages, or the public repo's rendered files).
Format (proposal, confirm in R05.1): a comment line directly above each problem, for example `% TAG type=interpretation skills=U2.3,C4 pts=12 time=8`, with a fixed vocabulary of problem types (for example computation, interpretation in context with units, qualitative or graph reading, Python-output reading, modeling, proof or explanation).
Safeguards: (1) a script (`exam_tags.py`) extracts tags into a CSV for coverage and item analysis (feeds R12.6 and the post-semester review); (2) a check that every problem has a tag and every skill is assessed at least once across the semester (R05 acceptance); (3) a check that no tag text appears in compiled PDFs or in generated website pages; (4) if the exam sources are in a public repository, decide whether the comment lines may be committed (the tex repo is separate from the public web repo; confirm its visibility).
Open: whether the tex repo (Overleaf branch) is shared with anyone who could see the comments; whether solutions PDFs given to students should be built from files that omit comments.

Visibility confirmed 2026-12-19: the tex repo (`math_341_diffeq_tex`) is **private**, so the comment tags may be committed there; safeguard (4) is settled. Safeguard (3) still applies to anything compiled into public PDFs or copied to the public web repo.
### Q30. Homework problems: custom statements versus textbook references
Status: **decided 2026-12-21** (was: preferred direction, confirm per set) | Affects: D02, R09, R10
Observation: Fall homework mostly cites Logan exercises by number; the book has typos in many problems.
Direction: Spring homework problems are written out in full on the homework sheets (custom or adapted from the book, with typos fixed and units and context stated), rather than citing textbook numbers. The textbook exercises become a posted 'supplementary problems' list by section for students to use on their own and for in-class examples. The homework revision map in `topics_details.md` (which lists Fall Logan exercises by page) is then a source list to adapt from, not the final problem list.
Consequences: more writing time for D02 (raise the estimates); every problem needs a verified answer (answer keys private); the supplementary list needs to be checked for typos or at least flagged; this fits R09 (units and interpretation parts) and Q26 (self-contained setups).
Open: whether to keep a few unmodified textbook problems; how to publish the supplementary list (a page or in the key examples pages).

Decision (2026-12-21, after HW1-HW2): every collected problem is written out in full (original problems, since the Logan exercise texts were not available when writing); the Fall textbook selections become a 'Recommended textbook practice (not collected)' list on each set; Fall custom problems (e.g. Fall HW04 numerics) are reused verbatim where they fit.
### Q31. Everything printed must work in grayscale
Status: **decided** 2026-12-15 | Affects: all PDFs (exams, solutions, study guides, formula sheets, syllabus, calendar, homework, key examples pages), all figures
Decision: the instructor prints in black and white only, so every PDF, and every figure that can end up in one, must be fully legible and unambiguous in grayscale. Color may be used as decoration or redundancy, never as the only carrier of meaning.
Rules: (1) distinguish curves by line style (solid, dashed, dotted, dash-dot) and markers, plus direct labels, not by color alone; (2) shaded regions get hatch patterns or clearly different gray levels; (3) use a gray-safe, perceptually uniform colormap or a gray colormap for heat maps and slope-field color coding; (4) hyperlinks in print builds use black or underline (no blue-only meaning); (5) no colored text carrying instructions, and no light colors (yellow, light green) for text or thin lines; (6) exam figures are produced in a grayscale-first style and checked in grayscale; (7) callout boxes and tables must have borders, not only colored backgrounds.
Implementation: F06 creates a shared matplotlib style (line-style/marker cycler, gray-safe colormaps) and LaTeX settings, plus a grayscale preview/check script run for every PDF; it is part of the global definition of done.

### Q32. Dates on notes and slides follow the calendar (week level)
Status: **decided** 2026-12-15 | Affects: R02, all notes and slides
Decision: every long-form notes page and slide deck shows the week in which its section is taught (for example "Week of Feb 8"), generated from `schedule/calendar.yml` by the calendar builder (as MATH 114's `build_calendar.py` does for slide decks), replacing `date: today` in the slides. The exact class days stay in the calendar only. A section that spans two weeks shows its first week plus "continues the following week". Review pages and exam study guides use the exact exam dates. A verify check confirms that every note and deck is on the calendar and that its date line matches; a file not on the calendar produces a warning. Rationale: week-level dates survive snow days and flex-day shifts, and keep the exact dates in one place.

### Q11. Which copy of the LaTeX materials is canonical?
Status: **decided 2026-11-30** | Blocks: F05, every tex task
The website repo has a gitignored `course_materials/` with Exams, Handouts, Homework, ModelProject and Syllabus that duplicate the LaTeX repo. 
Rec.: the LaTeX repo is canonical; either delete the copy or make it a read-only mirror refreshed by a script. Never edit it.
Decision: The LaTeX repo is canonical. The gitignored `course_materials/` copy in the website repo has been deleted by you (verified absent 2026-11-30). Do not recreate it.

### Q12. How are labs submitted and graded, and what are the fallbacks? (R10)
Status: **decided 2026-11-30** | Was blocking: R10.1, R10.9, R10.11
Decided: labs are a required part of homework sets, specified per assignment, and graded as part of the homework grade (no separate lab category).
Options for submission: share-link to the student's Colab copy; download as PDF/`.ipynb` and upload to the LMS; answers typed into an LMS quiz. Decide integrity safeguards (the AI-use policy already exists), the grading rubric (completion + correctness of key outputs + one written interpretation with units), a resubmission window, and fallbacks for students without Google accounts or during outages (local conda environment from `diffeq_py_environment.yml`, existing `apps/` HTML tools).
Rec.: download as PDF with outputs visible and upload to the LMS, plus the `.ipynb`; completion-and-rubric grading; one resubmission per lab.
Decision: adopt the recommendation. Students download the completed notebook as a PDF with outputs visible and upload it to the LMS together with the `.ipynb`; graded by rubric (completion, correctness of key outputs, one written interpretation with units); one resubmission per lab. Fallbacks (students without Google accounts, Colab outages): local conda environment from `diffeq_py_environment.yml` and the existing `apps/` HTML tools; documented on `labs.qmd`. The existing AI-use policy applies. Note: because labs are graded inside homework, the rubric is applied to the lab portion of each assignment, and the resubmission rule applies to that portion.

Amended 2026-12-19 (Q24): labs are graded for completion as part of their homework set; the rubric's 'correctness of key outputs' criterion is dropped (labs keep self-check cells and the interpretation-with-units prompt, which must be completed). No lab resubmission (removed 2026-12-19).
### Q13. Where do notebooks live, and how do students open them?
Status: **decided 2026-11-30** | Blocks: R10.1
Today the Colab links point at `_site/*.ipynb` (auto-exported from the notes). For required labs I recommend a dedicated, hand-authored `notebooks/` folder in the website repo with stable filenames (`lab01_slope_fields.ipynb`, ...), opened via `https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/notebooks/<file>` and a "Save a copy in Drive" instruction. Keys are not in the repo (see R10.10).
Decision: Hand-authored notebooks in a `notebooks/` folder of the website repo with stable filenames (`lab01_slope_fields.ipynb`, ...), opened via `https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/notebooks/<file>` with a Save-a-copy instruction. Answer keys are kept out of the public repo (R10.10).

### Q14. Does the DE model project stay, and does it change? (R09)
Status: **decided 2026-11-30** | Blocks: R09.8, Q3
Fall: 5% of the grade, guideline in `de_model_project.qmd` and `ModelProject/MATH341_DEModelProject.tex`. R09 (modeling, units, interpretation) suggests adding a units/dimensional-analysis and interpretation criterion to its rubric, and possibly connecting it to a notebook lab.
Decision: Keep the DE model project the same for Spring 2027 (5% of the grade, same guideline and rubric). The interpretation/units emphasis (R09) is applied elsewhere (notes, homework, exams, labs). Task R09.8 is dropped.

### Q15. LMS and mid-semester logistics
Status: **decided 2026-11-30** | Blocks: D09
Fall syllabus says "course learning management system" without naming it (MATH 114's materials mention Brightspace). Confirm the LMS, and the gradebook categories for Q3.
Decision: Brightspace is the LMS. Gradebook categories per Q3 plus the A&P bonus (D09).

### Q16. Textbook and external details
Status: **decided 2026-11-30** | Blocks: R01.1
Confirm Logan, *A First Course in Differential Equations*, 3rd ed., remains required; confirm office hours, final-exam time/room, add/drop and withdrawal dates for Spring 2027.
Decision: Same textbook as Fall 2026 (Logan, *A First Course in Differential Equations*, 3rd ed.). Office hours as on the MATH 114 Spring 2027 syllabus: Tuesdays 10:00-11:00 a.m. and 1:00-2:00 p.m.; Wednesdays 10:00-11:00 a.m.; LSC 319A; by appointment otherwise. Still to confirm when posted: final-exam date, time and room; add/drop and withdrawal dates (MATH 114's calendar gives Feb 2 and Apr 9, same university calendar).

---

### Q33. Where Spring 2027 LaTeX work happens (Overleaf vs local; branch in the tex repo)
Status: **decided 2026-12-19** | Was blocking: F01 (tex branch only), PLAN section 8
Facts: the tex repo is connected to Overleaf through Overleaf's GitHub sync, which only syncs with the repository's default branch (`main`); when a sync conflicts it pushes an `overleaf-YYYY-MM-DD-HHMM` branch (Nov 26 was merged; a June one, `overleaf-2026-06-25-1155`, is still on origin with one commit touching `ModelProject/vanderpol_poster.tex`, 66 commits behind `main`). Unlike the web repo, nothing in the tex repo is deployed to students, and the Fall state is preserved by the `fall2026-final` tag.
Options: (a) no long-lived branch in the tex repo: Spring work on `main`, locally (latexmk, and Claude's sessions) and on Overleaf when convenient; (b) a `spring2027-revisions` branch in the tex repo, worked on locally only, with Overleaf idle or limited to `main` until a merge; (c) Overleaf only.
Rec.: (a). The branch exists in the web repo to keep the live site stable; the tex repo has no live output, and Spring files go into new folders (`Exams/Spring2027/`, `Homework/Spring2027/`, `Syllabus/MATH341Spring2027.tex`), so Fall files are not overwritten. A branch would cut Overleaf off (b) or create conflict branches. Rules: pull before every local session and push after it; on Overleaf, sync from GitHub before editing and push to GitHub after; do not edit the same file in both places on the same day; commit messages keep the task-ID prefix. Delete the stale June Overleaf branch once you confirm its poster edit is not needed.
Decision: (a), as recommended. No branch in the tex repo; Spring LaTeX work on `main` (locally and on Overleaf), with the sync rules above. The stale June Overleaf branch can be deleted after a check.

### Q34. Archive of the Fall 2026 website
Status: **decided 2026-12-19** | Was blocking: F01 (archive part)
Rec.: the `fall2026-final` tag is the archive; the live site (deployed from `main`'s `_site/`) stays the Fall site until release D11.1 (Jan 25), after which Fall can be rebuilt from the tag if ever needed. Optional: turn on Netlify branch deploys for `spring2027-revisions` to preview the Spring site before the merge (a Netlify setting only you can change).
Decision: as recommended. The `fall2026-final` tag is the archive; the live site stays Fall until D11.1; Netlify branch deploys optional (your setting).

### Q35. Names of the two Laplace translation properties
Status: **decided 2026-12-21** | Affects: R06, R12, R14, D02, R05 formula sheets
Materials used five names (shift property, first shift property, first shifting theorem; switching property, second shifting theorem).
Decision: use Logan's names, **shift property** (e^{at}f(t) <-> F(s-a)) and **switching property** (H(t-a)f(t-a) <-> e^{-as}F(s)), in all notes, slides, examples, solutions, handouts, homework and exams. Mention 'first/second shifting theorem' once, in Notes 6, so students recognize the names in other sources.

### Q36. Homework coverage rule and due dates
Status: **decided 2026-12-21** (D01) | Affects: D02, R02, R01, R10
The draft due dates were set before the day map; against it most sets fell due on or before the day their material was taught.
Decision: 10 sets; a Friday set covers material taught through the Wednesday before: HW1 Fri Feb 5 (Notes 1, slope fields, separable; Lab 1); HW2 Fri Feb 12 (linear first-order, numerics A; Lab 2); ungraded practice on phase lines before Exam 1; HW3 Fri Feb 26 (bifurcation, existence/uniqueness, second-order motivation); HW4 Fri Mar 12 (constant coefficients, undetermined coefficients, variation of parameters; resonance as practice); HW5 Fri Mar 19 (light: transforms from the definition); HW6 Fri Apr 2 (Laplace properties, Heaviside, inverse/partial fractions, IVPs, discontinuous forcing); HW7 Fri Apr 9 (impulses, transfer function, systems motivation, 2x2 algebra); HW8 Fri Apr 23 (2x2 eigenvalues/eigenvectors, Notes 10); HW9 Fri Apr 30 (Notes 11 phase plane, nonlinear equilibria and linearization; Lab 4); HW10 Wed May 5 (nonlinear phase portraits; Lab 5; numerics B and applications as practice). Nothing collected Fri Feb 19 or Fri Apr 16. HW10's date (Wed May 5, the Exam 4 review day, rather than Mon May 10 after the exam) is Claude's choice, consistent with Q22's aim of collecting nothing right after an exam; change it if you prefer.

### Q37. Exam aids, final weighting, late homework
Status: **decided 2026-12-21** | Affects: R01, R03.3, R03.4, R05 (formula sheets)
Decision: (a) Calculators: Fall 2026 policy kept (non-programmable scientific calculator allowed; bring your own; no sharing; no other devices). (b) Formula sheets are allowed on MATH 341 exams: one is attached to each exam and posted in advance as a study aid; no other notes. (c) The final weights the four units roughly equally. (d) Late homework: MATH 114's policy (up to two emailed late requests before the due date, each up to two class days; after that, minus 10 percentage points per class day; nothing accepted after the last day of class).

### Q38. Exam blueprint, exam review pages, make-up forms
Status: **decided 2026-12-21** | Affects: R05
Decision: (1) The exam blueprint (private, tex `Exams/Spring2027/BLUEPRINT.md`) is approved as drafted: 100 points, 5-6 problems, at most 40 estimated student-minutes (instructor solve time about 16 minutes or less), about 2.5 points per estimated minute, and private tags in MATH 114's format `% ASSESS | problem=... | type=... | skills=... | time=...` (this replaces the `% TAG` format proposed in Q29). (2) Each exam gets a MATH 114-style review page (problems by skill with collapsible answers, then a sample exam with answers); `review_01.qmd` is now the Exam 1 review, and Fall's techniques review moved to `moved_content/review_01_fall2026.qmd` (not rendered). Reviews 2 and 3 stay as topic summaries until their exams' review pages replace or join them. (3) Make-up Form B for an exam is written only when a make-up is needed (the tooling supports it).

## Homework revision map (summary; details in `math_341_diffeq_tex/topics_details.md`)

| Fall set (Logan pages) | Fate in Spring | What must change |
|---|---|---|
| HW01 (1.1: p.9-11) | Kept as Spring HW1 | Add variables/parameters, units, classification problems |
| HW02 (1.1.3 p.15; 1.3 p.26-30; 1.4 p.41-44, 53-54) | Split between HW1 and HW2 | Slope-field work becomes Lab 1; add separable IVPs; trim |
| HW03 (1.5: p.63-66, 70-73) | Kept as HW3 (due after Exam 1, Q22) | Add interpretation with units |
| HW04 (numerics problems 1-2; 2.2-2.4: p.90-124) | Numerics problems to HW2 (Lab 2); the rest to HW5 | Add by-hand Euler/RK2; resonance problems; oscillator interpretation |
| HW05 (3.1 p.144-146; 3.2.1 p.156-157) | Definition part to HW6; IVP part to HW7 | Add definition computations and many Heaviside problems |
| HW06 (3.2.1 p.157-158) | Merged into HW7 | All Laplace IVP solving in one set; add piecewise forcing |
| HW07 (3.3 p.162; 3.4 p.173-174; 2x2 matrices) | Convolution part retired; impulses to HW7; matrices to HW8 | No convolution; add inverse, trace, Cramer's rule; fix 'Exam 2' reference |
| HW08 (4.1-4.3: p.190-207) | HW8 and HW9 | Replace any elimination problems; add Hamilton/population problems |
| HW09 (4.4-4.5: p.217-236) | HW9 and HW10 | Add trace-determinant problems and Lab 4 |
| HW10 (5.1: p.257-258) | HW11 | Add Lab 5, population models, numerics for systems |
| HW11 (existence and uniqueness) | Moves to HW4 | Reduce to the new note's criterion; add Torricelli; decide existence statement |
| HW12, HW13 | Empty shells, retired | |

## Decision log (move answered questions here)

| Date | Question | Decision | Affects |
|---|---|---|---|
| 2026-12-22 | Notes 11 scope (Q23 follow-through) | Nonhomogeneous systems (Logan 4.6) moved out of Notes 11 and examples_09 (Examples 5-6) into the new additional topic `topics_11_r01.qmd`; constant input x'=Ax+b stays core (Notes 9, examples_09 Example 4). Fall Notes 11 examples 4.45 (circuit) and 4.46 (tanks) dropped to fit 3 days; glucose-insulin kept. Trace-determinant figure: web copy of Handouts/trace_determinant_plane.tex with course names, as images/trace_determinant_plane.svg | R09.4, R13.6 |
| 2026-12-21 | select_solutions.qmd (Fall's 'Solutions to Select Homework Exercises', unlisted) | Left deleted for now: it follows Fall homework numbering, and public homework solutions sit uneasily with private answer keys. It went missing through an accidental commit (77bad9a); recover with `git checkout fall2026-final -- select_solutions.qmd` if wanted | R02, D02 |
| 2026-12-21 | Q38 Exam blueprint, review pages, make-up forms | Blueprint approved as drafted (100 pts, 5-6 problems, at most 40 estimated student-minutes, about 2.5 pts/min, MATH 114-style `% ASSESS` tags); review_01.qmd replaced by a 114-style Exam 1 review page with a sample exam (Fall techniques review kept in moved_content, unlisted); make-up Form B written only when needed | R05 |
| 2026-12-21 | Exam 2 review page; Laplace summary renamed | review_02.qmd is now the Exam 2 review (114-style, 20 problems and a sample exam), matching review_01 = Exam 1. Fall's Laplace transform summary, the old review_02.qmd, stays live as laplace_summary.qmd (listed under Topic summaries; R06.5 and R06.7 now point to it). Old /review_02 links now open the Exam 2 review | R05, R06 |
| 2026-12-22 | R15.1, R14.1 design choices | Notes 1 keeps the 3Blue1Brown embed (also embedded at the top of videos.qmd); Videos and Key Examples go in the Resources menu; key-example entries show each example's statement and final answer plus the link (extends Q27); key-example PDFs are generated as LaTeX in the tex repo (Handouts/KeyExamples/) and built with LuaLaTeX, like the study guides. Video titles and lengths still to fill (YouTube not reachable from the build environment) | R14, R15 |
| 2026-12-22 | Laplace rewrite details (R06.3) | Notes 6-8 keep their Relevant Videos sections until videos.qmd exists (R15.2), so no link points to a missing page; the two convolution videos moved to topics_06_r01. Delta notation: $\delta(t-a)$ in the notes, with $\delta_a(t)$ mentioned once (Logan's form). Notes 6 table adds $1/(s^2+k^2)^2 \leftrightarrow (\sin kt - kt\cos kt)/(2k^3)$ and $t^ne^{at}$, drops convolution, scaling, $t^a$ and $t f(t)$ rows. Numerical checks of impulse problems model the impulse as a jump in $x'$ (exact) instead of a narrow pulse | R06, R15 |
| 2026-12-22 | Laplace examples pages (R06.4) | examples_06 keeps IVP and impulse examples, renumbered 1-6 (old anchors #example-7..9 now #example-4..6); its three convolution examples moved to topics_06_r01. Transfer function written $K(s)$ with impulse response $k(t)$ everywhere (Fall used $H(s)$, which clashes with the Heaviside $H$). Solutions pages left as they are until D03 rewrites them for the Spring homework | R06, D03 |
| 2026-12-21 | DE model project dates | Topic proposal due Fri Mar 19; final submission due Mon Apr 26 (project page, tex guideline, syllabus, calendar) | R01, R02, Q14 |
| 2026-12-21 | Q30, inserted-notes titles | Q30 decided: collected problems written in full, textbook exercises as a not-collected practice list. Titles 'Notes 2.5', 'Notes 3.5', 'Notes 3.6', 'Notes 12.5' kept | D02, R13, R07 |
| 2026-12-21 | Labs (R10.1) | Approved (LABS_ARCHITECTURE.md): required Labs 1, 2, 4, 5; Lab 3 optional; Lab 6 dropped (BL-13); Lab 5 opens Wed Apr 28; AI sentence for labs adopted ('you may ask an AI tool to explain an error message or a Python command; the code and the written interpretation must be your own') | R10.2-R10.12, R01, calendar |
| 2026-12-21 | Q17 details, R12.1 | Exam-style standard approved (EXAM_STYLE.md): about one per class day, at least two per skill before its exam; label 'Exam-style · skill · about N min' in a double-bordered box; solutions collapsed in the long-form notes; statement only on slides | R12.2-R12.7, R05.1 |
| 2026-12-21 | Units conventions (R09.1) | Approved (UNITS_CONVENTIONS.md): box labels 'Units check' and 'What does this mean?'; finance example kept in Unit 1; CSS added to styles.css and slides.css; checklist in _COURSE-NOTES.md | R09.2-R09.7, R06, R07, R08, D02, R05 |
| 2026-12-21 | Numerics split (R07.1) | Design and S1.4 exam scope approved (NUMERICS_SPLIT.md); notes_14 becomes a stub page linking to notes_02_r01 and notes_12_r01, removed from the sidebar, deleted at the summer renumbering | R07.2-R07.8, R10 Lab 2, D02.1, R05.3 |
| 2026-12-21 | Q37 exam aids, final, late HW | Fall calculator policy kept; formula sheets allowed on exams; final weights units roughly equally; MATH 114 late-homework policy; syllabus drafts approved (SYLLABUS_TEXT.md) | R01, R03, R05 |
| 2026-12-21 | Skills list (R04.1) | Approved (SKILLS.md): course skills C1-C8 and unit skills S1.1-S4.5 with S3.5 split (S3.6 2x2 eigenvalues/eigenvectors); the syllabus's four learning outcomes stay unchanged, with the skills listed under them | R04.2, R05.1, R12, R14, R15, Q29 tags |
| 2026-12-21 | D01 map; Q7 amended; Q36 | Day-by-day map approved (SEQUENCE.md); bifurcation moves to Exam 2; homework rule 'covers material through the Wednesday before', 10 sets (HW10 Wed May 5) | R02, R03.1, R04.1, D02, R05, PLAN 7 |
| 2026-12-21 | Laplace structure (R06.2) | Approved as in AUDIT_LAPLACE.md sec. 8: Notes 6 definition/properties/inverse (3 days), Notes 7 IVPs incl. a worked-problems day (3.5), Notes 8 impulses and transfer functions without convolution (1.5), convolution in topics_06_r01, toolkit handout | R06.3-R06.7, D01 |
| 2026-12-21 | Q35 property names | 'Shift property' and 'switching property' everywhere; 'first/second shifting theorem' mentioned once | R06, R12, R14, D02, R05 |
| 2026-12-19 | Q12 amended | Lab resubmission removed | R10, R01 |
| 2026-12-19 | Q24 (complete), Q12 amended | Homework and labs graded for completion; labs are part of their homework set, no separate lab score or correctness rubric | D02, R10, R01, D09 |
| 2026-12-19 | Q29 repo visibility | Tex repo is private: exam tags (and answer keys) may be committed there; the web repo is public | R05.9, R10.10 |
| 2026-12-19 | Q9 Laplace observations | Rewrite targets partial-fraction form selection, when/how to use each shift theorem, piecewise functions as Heaviside combinations | R06, R12, R14 |
| 2026-12-19 | Q22, Q23 | HW3 folded into the Feb 12 set (10 graded sets); HW6 light; HW9 kept. Unassigned Logan sections stay out | D02, R03.3, R05, R13 |
| 2026-12-19 | Q24 (partial) | Keep jokes and history essays (essays revised for less repetition, more applications/extensions); grading mode and lab scoring open | D02 |
| 2026-12-19 | Q33, Q34 tex workflow, Fall archive | Tex repo: Spring work on `main` (no branch; Overleaf sync kept). Web repo: `spring2027-revisions` branch. Fall archive = `fall2026-final` tag | F01, PLAN 8, D11 |
| 2026-12-19 | Post-semester review, scope freeze | Added F07 (post-semester review, incl. course evaluations when released and AI-tools policy; target Jan 15) and F08 (scope freeze Fri Jan 22) | tracker, SPECS |
| 2026-11-30 | Q1 meeting pattern | MTWF 9:00-9:50 a.m., LSC 329 | R02, D01, R03 |
| 2026-12-01 | Q2, Q7 exam dates and blocks | Plan A: Wed Feb 17, Tue Mar 16, Tue Apr 13, Fri May 7; blocks as in Q7 | R02, R03, R05, R01 |
| 2026-11-30 | (history) Q2 | Earlier adopted MATH 114's dates, then put on hold | |
| 2026-12-01 | Q17 refined: lecture format | Mixed approach, applied sparingly: slides keep definitions, recipes, figures and visual/modeling examples in full; selected hand-skill (exam-style) examples appear as problem statements with an Exam-style marker and are solved live; long-form notes keep every full solution and the code; labs own the code-writing. Pilot on notes_02_r01 and one Laplace note; review after Unit 1 | R12, R07, R06, R10 |
| 2026-11-30 | Q17 worked examples | Stay in slides and long-form notes (MATH 341 differs from 114 here) | R12 |
| 2026-11-30 | Q9a impulse and transfer function | Stay in core Laplace unit | R06 |
| 2026-11-30 | Convolution | Moves from core Laplace to an additional topic | R06.7 |
| 2026-11-30 | Q3 grading weights | Exams 65 (20/20/15/10), final 20, homework 10 (labs required inside HW sets), project 5 | R01, R03, R10, D09 |
| 2026-11-30 | Q6, Q11, Q13, Q14, Q15, Q16 | Keep filenames and retitle; LaTeX repo canonical (course_materials deleted); notebooks/ folder; model project unchanged; Brightspace; same textbook, 114's office hours | R07, R10, R09, D09, R01 |
| 2026-11-30 | Numerics placement | Part A (textbook 6.2: first-order IVP methods) goes after first-order linear equations (1.4) and before stability/phase line (1.5), i.e. between notes_02 and notes_03 as `notes_02_r01`; notes_02 is not split; Part B (6.3 systems, solve_ivp, stiffness) stays with nonlinear systems | R07, D01 |
| 2026-11-30 | Naming of inserted notes | New sections between existing notes are named `notes_NN_rMM` (+ `_slides`, and `examples_NN_rMM` likewise), placed in `_quarto.yml` order; numerics Part A = `notes_02_r01`, linear algebra = `notes_08_r01` | R07, R08, D07 |
| 2026-11-30 | Homework collection | Collected on Fridays (MATH 341) | R01, R03.3, D02 |
| 2026-12-01 | Q10 linear algebra scope; topic blueprint | 2x2 only inside a Notes 9 rewrite; elimination cut; instructor's `topics_details.md` (tex repo) adopted as the topic-by-topic blueprint for D01 | R08, R13, D01 |
| 2026-12-15 | Q32 week-level dates | Notes and slides show the week of the section from calendar.yml; exact days only in the calendar; verify check | R02 |
| 2026-12-15 | Q31 grayscale printing | All PDFs and figures must be legible in grayscale; shared figure style and check script (F06); added to definition of done | all |
| 2026-12-14 | Q30 homework sourcing | Preferred: custom full-statement homework problems; textbook exercises become a supplementary list | D02 |
| 2026-12-14 | Fall observations | Lateness/absence, exam length, sketching confidence, homework typos recorded in BACKLOG | R05, R11, R13.10, D02 |
| 2026-12-14 | Q29 private exam tags | Problem type and learning-objective tags in LaTeX comments, never shown to students; extraction script and checks | R05, R04 |
| 2026-12-14 | Q28 videos page | 114-style videos.qmd with timestamps replaces per-notes video sections; one embed may stay; new revision R15 | R15 |
| 2026-12-14 | Q27 key examples pages | Public; index over existing examples; PDF per page; flexible number of examples per skill; new revision R14 | R14 |
| 2026-12-12 | Q26 applied, not intimidating | Seven conventions: phenomenon first, physics as a recipe, non-physics models in every unit, parameters and units first, self-contained setups, day-one syllabus line | R01, R05, R09, D01 |
| 2026-12-02 | Q25 exam cover | No cartoon; no feedback-questionnaire last page (added 12-03); cover modeled on MATH 114 (title block, score table, joke box) with a printed joke on every exam; no bonus problems | R05, R11 |
| 2026-12-01 | Homework plan | 11 Spring sets (as in Fall), Fridays Feb 5, 12, 19, 26, Mar 12, 19, Apr 2, 9, 16, 23, 30; per-set changes recorded in `topics_details.md` (tex repo). HW12/HW13 shells retired. No convolution or elimination in any problem; every set gets an interpret-with-units part and, where assigned, a required lab part | D02, R09, R10 |
| 2026-12-01 | Q19, Q20 | Stiffness in notes_12_r01 with systems; interacting populations first appear in the rewritten Notes 9 motivation (linear case), nonlinear versions in Notes 12-13 | R07, R08, R13 |
| 2026-12-01 | Q18, Q21, exact equations | Numerics Part B = `notes_12_r01`; Laplace IVP solving entirely in Notes 7; new additional topic on exact equations (`topics_02_r01`, name suggested by Claude) | R07, R06, R13 |
| 2026-11-30 | Q4 A&P bonus | Up to +3 points, MATH 114 weekly scheme, added before rounding, capped at 100 | R01, R11 |
| 2026-11-30 | Q12 lab submission | PDF with outputs + .ipynb to LMS, rubric, one resubmission, local/apps fallback | R10, D02 |
| 2026-11-30 | Q5 other extra credit | No corrections; write-your-own-problems removed from syllabus; no exam bonus items | R01, R05, R11 |
| 2026-11-30 | Q8 Laplace position | Stays before linear systems | D01, R06 |
| 2026-11-30 | Split of notes_14 | Part A (first-order IVP methods) moves after separable equations; Part B stays with systems | R07 |
| 2026-12-22 | Skill wording (R04.2) | The syllabus (index.qmd = MATH341Spring2027.tex = SKILLS.md) is the single source; study guides copy it word for word. S3.3, S4.2-S4.5 reworded to match what is taught and examined; S1.4 uses "modified Euler". tools/check_syllabus.py checks qmd vs tex drift | R01, R04, R05 |
| 2026-12-22 | Link policy | Links between website pages are relative (.qmd targets, checked by Quarto at render); PDFs, lab notebooks, README and anything sent out use absolute links. tools/ipynb_absolute_links.lua rewrites relative links to live-site addresses in the Colab (.ipynb) copies of pages | D07, D10 |
| 2026-12-22 | Python versions (D08) | diffeq_py_environment.yml matches Colab's default runtime (Python 3.13, numpy 2.4, scipy 1.16, matplotlib 3.10, sympy 1.14), since students use Colab; the instructor may render with a newer environment (now 3.14 / scipy 1.17); tools/run_all_code.py checks all page code and labs under a given environment each semester | D08, D10 |
| 2026-12-26 | Practice bank figures | The Fall slope-field matching figures (Figures/figure1-4.png, color, dashed nullclines) stay as they are in the Spring bank; they read in grayscale through the dash pattern | R05.8, Q31 |
| 2026-12-26 | AI-tools policy (F07e) | No new policy needed: the syllabus *Use of AI* section (calculator analogy) covers homework, and the lab sentence adopted 2026-12-21 covers labs (R10.11 done). Revisit after Unit 1 only if lab or homework submissions show a problem | F07, R10.11 |
