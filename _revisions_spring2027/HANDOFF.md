# Hand-off: MATH 341 Spring 2027 revision project

Written 2026-12-19 for a new Claude chat (possibly on a different computer and account). It gives full context on what the instructor has been doing and plans to do. **Read this file first, then follow "Where to start" at the end.**

## 1. Who and what

- **Instructor:** Jason Graham, University of Scranton Mathematics. GitHub user `jmgraham30`.
- **Course:** MATH 341 Differential Equations. Fall 2026 is ending (grading and final wrap up about Dec 19). He teaches it again in **Spring 2027**.
- **Textbook:** Logan, *A First Course in Differential Equations*, 3rd ed. (same book for Spring).
- **Meeting pattern (decided):** Mon/Tue/Wed/Fri 9:00-9:50 a.m., LSC 329 (same days as his MATH 114 section at 8:00).
- **Spring 2027 calendar anchors:** classes Wed Jan 27 to Fri May 14; Spring Break Feb 27-Mar 7; Easter Break Mar 25-29; mid-semester grades Mar 17; last day to withdraw Apr 9; final exam window May 17-21 (date, time and room not yet posted; MATH 114's final is 8:00 a.m. in LSC 329).
- **Current stage: planning only.** Nothing in the course materials has been changed for Spring yet. All work so far is in the planning folder `_revisions_spring2027/` (plus edits to `topics_details.md` and one line in `_quarto.yml`, see section 9). Do not edit course materials until the instructor says to start a task.

## 2. Repositories and environment

All on the instructor's Mac under `~/Documents/GitHub/`; the web repo is public and the tex repo is private (confirmed 2026-12-19), both with branch `main` (since 2026-12-19 both carry the tag `fall2026-final`; the web repo works on branch `spring2027-revisions`, the tex repo stays on `main` per Q33):

| Folder | Remote | Contents |
|---|---|---|
| `math_341_diffeq` ("web repo") | `github.com/jmgraham30/math_341_diffeq` | Quarto website (`notes_NN.qmd`, `notes_NN_slides.qmd`, `examples_NN.qmd`, `topics_NN.qmd`, `solutions_NN.qmd`, `index.qmd` = syllabus, `_quarto.yml`, `apps/`), committed `_site/` (deployed on Netlify at math341diffeq.netlify.app), and `_revisions_spring2027/` (the planning system) |
| `math_341_diffeq_tex` ("tex repo") | `github.com/jmgraham30/math_341_diffeq_tex` | LaTeX: `Exams/Fall2026/`, `Homework/Fall2026/` (HW01-HW13, HW12/HW13 are empty stubs), `PracticeBank/` (generator scripts), syllabus, `topics_details.md` (the instructor's topic blueprint), `REVISIONS_SPRING2027.md` (pointer to the planning folder). Overleaf is connected to a branch of this repo. LaTeX is built with LuaLaTeX via `latexmkrc` |
| `math_114_calc_I`, `math_114_tex` | same pattern, `jmgraham30/` | **MATH 114 (Calculus I, Spring 2027) is the model** for calendar tooling, exam kits, videos page, Quick Reference, A&P. Read-only reference for this project |

- Python environment: conda env `diffeq_py` (`diffeq_py_environment.yml`); Quarto uses `jupyter: diffeq_py`.
- Site build: `quarto render`, then commit `_site/` to deploy via Netlify. Slides are revealjs.
- 2026-12-02: `freeze: auto` was added to `_quarto.yml` so Python only re-runs for changed files. The first full render (creating and committing `_freeze/`) has not been done yet.
- Both repos were clean and in sync with origin when this file was written (apart from this file).
- Claude can only reach the folders the instructor connects to the session; if a new session cannot see them, ask him to use "Add folder" in the Claude desktop app.

## 3. The planning system (`_revisions_spring2027/`)

| File | Purpose |
|---|---|
| `README.md` | How the system works; commands; a session-start prompt |
| `PLAN.md` | Scope, anchors, course map, phases P0-P5, dependency graph, batch-by-file table, just-in-time release schedule, git/deploy strategy, risks, global definition of done |
| `SPECS.md` | One spec per revision (R01-R15), foundations (F01-F06), derived work (D01-D12) |
| `DECISIONS.md` | Decisions Q1-Q32 with options, recommendation, decision; decision log |
| `tracker.csv` | 124 tasks (id, title, rev, phase, status, priority, depends_on, repo, effort_h, target, files_modify, files_create, verify) |
| `status.py` | `summary`, `ready`, `blocked`, `due N`, `show ID`, `files TEXT`, `set ID STATUS`, `done ID "note"`, `inventory`, `validate` (standard library only; run from anywhere) |
| `scan_stale.sh` | Finds leftover Fall 2026, three-exam and extra-credit strings in both repos |
| `FILE_INVENTORY.md` | Generated (`status.py inventory`): files to modify/create and files touched by several tasks |
| `BACKLOG.md` | Fall 2026 observations (section A), idea backlog BL-01..BL-12 (B), rejected ideas (C) |
| `CHANGELOG.md` | What was actually changed |
| `EXAM_JOKES.md` | Five jokes for exam covers |
| `exam_dates_model.py` | Class-day simulation used to choose the exam dates (Plan A vs B) |

Status snapshot (2026-12-19): 124 tasks, about 495 estimated hours remaining (rough). Ready now: F01 (tag and branch, due Dec 21), F02 (write `_COURSE-NOTES.md` handoff for MATH 341, Dec 23), F03 (Fall retrospective, Dec 28), F06 (grayscale conventions, Jan 8), R01.4. Everything else waits on D01 (the day-by-day course map) and other P0/P1 tasks.

**Working rules agreed:** decide before editing; touch each file once (batch by file); verify every printed answer by computation (sympy/numpy); keep answer keys out of the public repo; update the tracker and log work; "just-in-time" delivery (only syllabus-level items and Unit 1 must exist before Jan 27; later units are finished before each unit starts); every PDF and figure must be legible in grayscale.

## 4. The instructor's 11 original requested revisions (plus later additions)

1. Spring 2027 syllabus (online qmd and LaTeX). 2. Course calendar like MATH 114's. 3. Four exams instead of three. 4. "Important skills to get out of class" syllabus section. 5. New exams and exam materials. 6. Revise Laplace notes and slides. 7. Numerical methods for first-order IVPs right after separation of variables. 8. Better linear algebra notes for linear systems. 9. More modeling, interpretation in context, units and dimensional analysis. 10. Required Colab notebooks (slope fields, numerics, phase portraits, ...). 11. Attendance and participation as the only extra credit.

Added later: **R12** exam-style worked examples in lecture (from student feedback), **R13** content changes from `topics_details.md`, **R14** key examples pages, **R15** videos page. Derived tasks D01-D12 (D01 course map, D02 homework, D09 LMS setup, ...) and F01-F06 foundations.

## 5. Decisions made (details in DECISIONS.md)

- **Q1** Meeting pattern MTWF 9:00-9:50, LSC 329.
- **Q2/Q7** Exam dates (Plan A): **Wed Feb 17, Tue Mar 16, Tue Apr 13, Fri May 7**, each with a review day before. Coverage (amended 2026-12-21): Exam 1 = Notes 1-2, numerics A, Notes 3 phase lines and stability; Exam 2 = bifurcation, existence/uniqueness, second-order motivation, Notes 4-5; Exam 3 = Laplace (Notes 6-8) plus systems motivation and 2x2 linear algebra (Notes 9); Exam 4 = Notes 10-13 with numerics for systems. Day-by-day map: `SEQUENCE.md` (D01, approved 2026-12-21).
- **Q3** Grading: exams 65% (best-first 20/20/15/10), final 20%, homework 10% (labs required inside homework sets, specified per assignment), DE model project 5%.
- **Q4** A&P is the only extra credit: up to +3 percentage points, MATH 114's weekly scheme (week starts at 100, two free absences, broad definition of participation), added before rounding, average capped at 100, visible to students on request.
- **Q5** No exam corrections sheet, no exam bonus items, "Write Your Own Exam Problems" removed from the syllabus.
- **Q6** Keep `notes_NN.qmd` filenames; retitle notes descriptively; new inserted material named `notes_NN_rMM` (also `_slides`, `examples_NN_rMM`, `topics_NN_rMM`); clean renumbering deferred to summer 2027 (BL-03).
- **Q8** Laplace stays before linear systems. **Q10** Linear algebra: 2x2 only, self-contained inside a rewritten Notes 9 (products, inverses, determinant, trace, Cramer's rule, eigenvalues, etc.).
- **Numerics:** first section (textbook 6.2) goes right after first-order linear equations (after 1.4, before 1.5) as new `notes_02_r01` (Part A of the old `notes_14`, split in two); Part B (numerics for systems, with stiff equations and `solve_ivp`) is `notes_12_r01`, between Notes 12 and 13 (Q18, Q19). **Q20** interacting populations first appear as the intro/motivation to linear systems.
- **Q21** All Laplace IVP solving lives in Notes 7 (Notes 6 = definition, properties, inverse; Notes 7 starts with the derivative formulas). Convolution becomes an additional topic `topics_06_r01`; exact equations become additional topic `topics_02_r01` (placed after the Bernoulli topic; not required). Impulse and transfer function stay in the core Laplace unit.
- **Q11** The LaTeX repo is canonical (the old `course_materials/` copy was deleted). **Q12** Labs: download notebook as PDF with outputs plus `.ipynb`, upload to LMS; graded for completion as part of the homework set (Q24, 2026-12-19); no resubmission; fallbacks for no Google account. **Q13** Notebooks in a hand-authored `notebooks/` folder opened through Colab links to the public repo; answer keys kept private. **Q14** DE model project unchanged. **Q15** LMS is Brightspace. **Q16** Same textbook; office hours Tue 10-11 and 1-2, Wed 10-11, LSC 319A.
- **Q17 / pedagogy:** keep worked examples in slides and long-form notes, "mixed approach, sparingly" (some exam-style examples with a consistent label); Q26 below also applies.
- **Q25** Exam cover: no cartoon; modeled on MATH 114's cover (title block, score table, joke box) with a printed joke on every exam (`EXAM_JOKES.md`); no feedback-questionnaire last page; no bonus problems.
- **Q26** Keep the course "applied" without intimidating non-physics students: phenomenon first; physics as a recipe (at most a page of derivation); non-physics models in every unit; study parameters and units before solving; dimensional analysis as a self-check; self-contained exam/homework setups; day-one syllabus line that no physics background is assumed.
- **Q27 / R14** Public key-examples pages (one per exam block), an index over existing examples (not a second set), printable PDF per page, flexible number of examples per skill. **Q28 / R15** MATH 114-style `videos.qmd` with timestamped key moments replaces per-notes "Relevant Videos" sections (one embed may stay, e.g. 3Blue1Brown in Notes 1; to confirm).
- **Q29** Every exam problem carries a private LaTeX comment tag (type, skills/learning objectives, points, time), never shown to students; `exam_tags.py` extracts and checks (R05.9). Check who can see the tex repo.
- **Q30** (preferred direction, confirm per set) Homework problems written out in full (typos in Logan exercises), textbook exercises become a supplementary list.
- **Q31** Everything printed must work in grayscale (the instructor cannot print in color): F06 builds a shared figure style and `check_grayscale.py`. **Q32** Notes and slides show the week they are taught ("Week of Feb 8"), generated from `calendar.yml` (R02.4).

## 6. Open items

- **Q9** What is wrong with the Laplace sections (needs his Fall observations on Notes 6-8) and **Q17** marker detail.
- **Q22** HW3, HW6, HW9 are due on the Friday right after an exam (Feb 19, Mar 19, Apr 16); keep, fold into the earlier set, or move the due date. **Q23** whether unassigned Logan material (4.6 nonhomogeneous systems, 5.2, 5.4, 5.5, 2.4.1 Cauchy-Euler) stays out. **Q24** homework format (keep jokes and history essays? completion vs correctness grading? lab scoring).
- Confirm "no exams in the last week of classes" and the class-day estimates; whether to keep an oscillator lab; Spring late-homework policy; number of Spring HW sets (draft is 11).
- Check by hand (the exercise texts were not visible, only numbers): whether Logan p.190 (4.1) exercises use elimination, whether p.162 (3.3) and p.173-174 (3.4) use convolution, whether Fall HW11 problem 1 needs an existence statement.
- Tex repo visibility: settled 2026-12-19, private (Q29).
- After the semester he wants to consider the course evaluations (especially comments) and decide on more revisions; plus exam item analysis, homework/lab data, downstream-course feedback, an AI-tools policy for labs and homework, and a scope-freeze date (suggested Jan 22). A "post-semester review" task has been proposed but not yet added.

## 7. Spring 2027 topic order and homework plan (summary)

Topic order is in `math_341_diffeq_tex/topics_details.md` (his blueprint, edited with agreed changes; each topic now has a "Homework" note) plus PLAN.md section 3. Course map: Unit 1 modeling, slope fields, separable and linear first-order, **numerics (new)**, phase line and bifurcation; Unit 2 existence/uniqueness (new), second-order motivation (new), second-order linear equations; Unit 3 Laplace transforms, systems motivation and 2x2 linear algebra; Unit 4 eigenproblem, solving linear systems, phase plane, nonlinear systems, numerics for systems, applications.

Homework (Q36, 2026-12-21): 10 sets; a Friday set covers material taught through the Wednesday before: HW1 Fri Feb 5 (Notes 1, slope fields, separable; Lab 1); HW2 Fri Feb 12 (linear first-order, numerics A; Lab 2); ungraded practice on phase lines before Exam 1; HW3 Fri Feb 26 (bifurcation, existence/uniqueness, second-order motivation); HW4 Fri Mar 12 (constant coefficients, undetermined coefficients, variation of parameters; resonance as practice); HW5 Fri Mar 19 (light: transforms from the definition); HW6 Fri Apr 2 (Laplace properties, Heaviside, inverse/partial fractions, IVPs, discontinuous forcing); HW7 Fri Apr 9 (impulses, transfer function, systems motivation, 2x2 algebra); HW8 Fri Apr 23 (2x2 eigenvalues/eigenvectors, Notes 10); HW9 Fri Apr 30 (Notes 11 phase plane, nonlinear equilibria and linearization; Lab 4); HW10 Wed May 5 (nonlinear phase portraits; Lab 5; numerics B and applications as practice). Nothing collected Fri Feb 19 or Fri Apr 16. The Fall-to-Spring map (which Fall HW goes where and what must change) is in `topics_details.md` ("Homework Plan for Spring 2027") and `DECISIONS.md`. Key changes: all Laplace IVP problems merge into one set; convolution and elimination problems removed; HW11 (existence/uniqueness) moves earlier and shrinks; 2x2 linear algebra practice expands; every set gets an interpret-with-units part; new Heaviside, units, classification and population problems must be written.

## 8. Fall 2026 observations that drive the redesign (BACKLOG.md section A)

Students want more lecture examples like exam problems. Many students late or absent at 9:00 a.m. Exams (especially Exam 2) too long for 50 minutes (four exams should help; a timing rule is in the R05 spec). Students are not confident sketching phase lines and nullclines (task R13.10). Textbook homework problems have typos, so custom full-statement problems are preferred. He expects more observations later; add them to BACKLOG.md.

## 9. Things I changed outside the planning folder

- `math_341_diffeq/_quarto.yml`: added `freeze: auto` under `execute:`.
- `math_341_diffeq_tex/topics_details.md`: Laplace IVP paragraph rewritten (all IVP solving in Notes 7), numerics Part B placed at `notes_12_r01`, "Additional Topics" (convolution, exact equations) added, a Homework note under each topic, and a "Homework Plan for Spring 2027" section.
- `math_341_diffeq_tex/REVISIONS_SPRING2027.md`: pointer to the planning folder.
Everything else (notes, slides, exams, homework, syllabus) is unchanged Fall 2026 material.

## 10. Caveats and limits

- Hour estimates, class-day counts and several target dates are my rough estimates, not instructor decisions. The one-third-of-period exam timing rule and the "half of application problems non-physics" target are proposals.
- Logan page ranges come from the table of contents only; exercise texts were not read.
- The completion of his unfinished Laplace IVP paragraph and the name `topics_02_r01` are my own wording/proposal (he accepted the structure).
- Run `python3 _revisions_spring2027/status.py validate` after editing the tracker; it should print `validate: OK`.

## 11. Working style that has worked

He answers decision questions quickly and often says "go with your recommendation", so give a short recommendation with reasons, then record the decision (DECISIONS.md decision log, SPECS, tracker, CHANGELOG) and run `validate`. He values concise, direct answers; ask only when the choice is really his. He prefers keeping existing structure and files where possible. Do not start changing course materials until he asks.

## 12. Where to start in the new chat

1. Confirm the folders are connected (`math_341_diffeq`, `math_341_diffeq_tex`; optionally the two MATH 114 folders).
2. Read, in order: this file, `README.md`, `PLAN.md`, the open items in `DECISIONS.md` (Q9, Q17, Q22-Q24), then run `python3 _revisions_spring2027/status.py ready` and `due 30`.
3. Likely next work: F01 (tag `fall2026-final` after the Fall term ends and create the `spring2027-revisions` branch in both repos), F02 (`_COURSE-NOTES.md`), F03 (Fall retrospective with his observations), F04 (resolve Q9/Q17/Q22-Q24), then **D01** (the day-by-day course map in `SEQUENCE.md`, the pivotal artifact), then R02 (calendar), R04.1 (skills list), F06.
4. Also ask whether he wants a "post-semester review" task and a scope-freeze date added to the tracker.

### Suggested opening prompt

> I'm continuing a project from another chat. Read `_revisions_spring2027/HANDOFF.md` first, then `README.md` and `PLAN.md` in the same folder (in the `math_341_diffeq` repo), and run `status.py summary` and `status.py ready`. Summarize where we are in a few lines, list the open decisions, and propose what to do next. Do not change any course materials until I say so.

## 13. Status update, 2026-12-21 (second chat)

Done in this chat (details in DECISIONS log, CHANGELOG, tracker):
- **Decisions:** F01 (tags, web branch; tex stays on `main`, Q33/Q34), F03 retrospective (RETRO_FALL2026.md), F04 (Q9, Q22-Q24, Q29 tex repo private, Q35 Laplace names, Q36 homework rule and 10 sets, Q37 exam aids/late HW), F07/F08 added.
- **Planning documents:** AUDIT_LAPLACE.md (R06.1-R06.2 approved), SEQUENCE.md (D01 approved, bifurcation moved to Exam 2), SKILLS.md (C1-C8, S1.1-S4.5 incl. S3.6), SYLLABUS_TEXT.md (R03, R10.11, R11 blocks), NUMERICS_SPLIT.md, UNITS_CONVENTIONS.md, EXAM_STYLE.md, LABS_ARCHITECTURE.md.
- **Tooling:** calendar builder (`schedule/`, calendar page, .ics/PDF), F06 grayscale style (`styles/`, `tools/check_grayscale.py`, tex `Styles/diffeq341print.sty`), `_COURSE-NOTES.md` in both repos.
- **Unit 1 course materials (first edits):** new notes_02_r01 (+slides, examples_02_r01), notes_12_r01 moved from notes_14 (refresh pending, R07.6), notes_14 stub; Notes 1-3 and slides revised (units, models, exam-style problems, sketching checklists, grayscale); Labs 1-2 + template (keys in tex `Labs/`); labs.qmd; HW1, HW2, phase-line practice set (+ keys) in tex `Homework/Spring2027/`.

Still open for Unit 1: examples_01/02 conventions pass (R09.2), fresh-Colab lab test after the merge (R10.12), week labels (R02.4), Exam 1 kit (R05, due Feb 3), syllabus pages (R01.1-R01.2), quarto render check of every changed page (not possible in the sandbox).

**Exams (2026-12-21, third chat).** The exam blueprint, tooling and the Exam 1 kit live in the private tex repo under `Exams/Spring2027/` (`BLUEPRINT.md`, `exam341.sty` in `Styles/`, `build_exams.py`, `verify_exams.py`, `exam_tags.py`, `Exam01/`). Nothing that reveals exam content goes in this public repo. Build with `python3 Exams/Spring2027/build_exams.py 01` from the tex repo root, then run `verify_exams.py` and `exam_tags.py`.

