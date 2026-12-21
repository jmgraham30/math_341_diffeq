# Master plan: MATH 341 Spring 2027 revisions

Status: **planning only** (written 2026-11-30, mid-Fall 2026). No course materials have been changed.

## 1. Scope

Twelve revisions (R01-R11 requested, R12 added from student feedback) plus the derived work they force (F = foundations, D = derived). Details in `SPECS.md`.

| ID | Revision | Main repos |
|---|---|---|
| R01 | Update syllabus for Spring 2027 (online and LaTeX) | web, tex |
| R02 | Course calendar like MATH 114's (generated from a YAML file; HTML, PDF, .ics) | web, tex |
| R03 | Four exams instead of three, with their own dates (Q2) | web, tex |
| R04 | "Important skills to get out of class" section in the syllabus | web, tex |
| R05 | New exams and exam materials (exam, solutions, study guide, formula sheet, review page, practice bank) | tex, web |
| R06 | Revise the Laplace transform notes and slides | web, tex |
| R07 | Move numerical methods for first-order IVPs to right after separation of variables | web |
| R08 | Better notes on the linear algebra needed for linear systems | web, tex |
| R09 | More emphasis on modeling, interpretation in context, units and dimensional analysis | web, tex |
| R10 | Colab notebooks (labs) that students must use: slope fields, numerics, phase portraits and more | web |
| R11 | Attendance and participation as the only extra credit | web, tex |
| R12 | Exam-aligned worked examples in the slides and notes (added 2026-11-30 from student feedback) | web |
| R15 | Videos page with timestamped key moments (MATH 114 model) replacing per-notes video sections (added 2026-12-14) | web |
| R14 | Key examples pages: public index of examples per skill, one page per unit, with printable PDFs (added 2026-12-14) | web |

## 2. Anchors (from the MATH 114 calendar; confirm for MATH 341)

- Classes begin **Wed Jan 27, 2027**; last day of class Fri May 14; final exam window May 17-21 (date not posted).
- **MATH 341 exams (decided 2026-12-01, Plan A): Wed Feb 17, Tue Mar 16, Tue Apr 13, Fri May 7**, each with a review day before it (DECISIONS Q2). Assumes no exams in the last week of classes; confirm.
- No class: Spring Break Feb 27-Mar 7; Easter Break Mar 25-29. Mid-semester grades due Mar 17. Last day to withdraw Apr 9.
- **MATH 341 meets Mon/Tue/Wed/Fri 9:00-9:50 a.m. in LSC 329** (confirmed 2026-11-30), the same days as MATH 114 (8:00-8:50). So 114's exam dates and Tuesday review days carry over directly (MATH 341 has its own exam dates, DECISIONS Q2).

## 3. Course map (summary; the approved day-by-day map is SEQUENCE.md, 2026-12-21)

Built from the Fall 2026 note sequence plus R06-R08. Section boundaries will move once class-day counts are known (D01 produces the real map).

| Segment | Content (Notes numbers are Fall 2026 files) | Ends with |
|---|---|---|
| Unit 1 (11 content days) | Modeling, units, what a DE is (N1); slope fields, separable, linear first-order (N2); **numerical methods for first-order IVPs (new `notes_02_r01`, textbook 6.2)**; phase lines and stability (N3); Labs 1-2 | **Exam 1, Wed Feb 17** |
| Unit 2 (9) | Bifurcation (end of N3); existence and uniqueness (new `notes_03_r01`); second-order motivation (new `notes_03_r02`); second-order linear, undetermined coefficients, variation of parameters, resonance (N4-N5); Lab on oscillators or the oscillator tool | **Exam 2, Tue Mar 16** |
| Unit 3 (11) | Laplace transforms (N6-N8, revised; convolution moved to an additional topic); systems motivation and self-contained 2x2 linear algebra (rewritten N9) | **Exam 3, Tue Apr 13** |
| Unit 4 (11) | Eigenproblem and solving linear systems (N10); phase plane (N11); nonlinear systems (N12); numerical methods for systems (new `notes_12_r01`); applications (N13); Labs 4-5 | **Exam 4, Fri May 7** |
| Wrap-up | Final flex days (about 4 class days May 10-14), additional topics, review | Cumulative final (window May 17-21; date to be posted) |

Content-day counts are my estimates (`exam_dates_model.py`); revise them with your Fall pacing.

**Pacing target (instructor, 2026-12-21):** Fall 2026 had about 6 spare days; four exams use about 2. Plan for about 2 spare days and give the remaining time to numerics for first-order IVPs and to worked problems on Laplace transforms and on eigenvalues/eigenvectors (BACKLOG A).

Decided: Laplace stays before linear systems, as in Fall. The `notes_14` split (Part A early, Part B with nonlinear systems) is also decided.

## 4. Phases and timeline

| Phase | Goal | Window | Exit criterion |
|---|---|---|---|
| **P0 Foundations** | Snapshot Fall, branch, handoff notes, retrospective, resolve open decisions | now to ~Jan 4 (grading and the final end Dec 19) | DECISIONS.md has no open item that blocks P1 |
| **P1 Architecture** | Course sequence v2 (unit map), exam coverage map, grading weights, calendar tooling, skills list, A&P scheme, notebook architecture, style conventions | Jan 4-Jan 8 | `SEQUENCE.md` approved; calendar.yml builds with no WARNING |
| **P2 Syllabus and calendar** | Syllabus (qmd and tex), calendar page/PDF/.ics, skills section, A&P and notebook policy text | Jan 8-Jan 20 | Students can be given the syllabus and calendar; LMS set up |
| **P3 Day-one readiness** | Everything needed for weeks 1-3: conventions applied to Notes 1-2, numerics unit, Lab 1-2, HW1-3, Exam 1 skeleton | Jan 11-Jan 26 | Site renders clean; Labs 1-2 run in a fresh Colab |
| **P4 Rolling delivery** | Each later unit's notes, slides, examples, HW, lab and exam are finished before the unit starts (section 7) | Jan 27-May 5 | Each unit's release checklist met by its deadline |
| **P5 Close-out** | Final exam, final QA, retrospective, backlog for the next cycle | Apr 20-May 20 | Retro written; backlog triaged |

Rationale: the course is taught live in Spring, so only Unit 1 plus all syllabus-level items have to exist before Jan 27. Everything else is just-in-time, which keeps revision work from piling up before the semester and lets Spring observations improve later units.

## 5. Dependency graph

```mermaid
flowchart LR
  F04[F04 Decisions resolved] --> D01[D01 Sequence v2 + exam map]
  F04 --> R11a[R11.1 A&P scheme]
  F04 --> R10a[R10.1 Notebook architecture]
  D01 --> R02[R02 Calendar]
  D01 --> R04a[R04.1 Skills list]
  D01 --> R07[R07 Numerics move]
  D01 --> R08[R08 Linear algebra]
  R06a[R06.1-2 Laplace audit + design] --> D01
  R09a[R09.1 Units/interpretation conventions] --> R07
  R09a --> R06b[R06 rewrite]
  R09a --> R08
  R09a --> R10b[R10.2 Notebook template]
  R11a --> R01[R01 Syllabus]
  R02 --> R01
  R04a --> R01
  R10a --> R01
  R04a --> R05a[R05.1 Exam blueprint]
  D01 --> R05a
  R07 --> R05b[R05.3 Exam 1]
  R05a --> R05b
  R06b --> R05d[R05.5 Exam 3]
  R08 --> R05d
  R05b --> R05f[R05.7 Final]
  R01 --> D11[D11 Release]
  R10b --> R10c[Labs 1-6]
```

Critical path to Jan 27: F04 -> D01 (which now also fixes the exam dates) -> R02 -> R01 -> D10 (QA) -> D11 (release), with R07 and Lab 1-2 in parallel.

## 6. Batch by file, not by revision

Several revisions edit the same files. Doing them separately means opening, re-reading and re-verifying each file two or three times. The rule: **when a file is opened, apply every pending revision to it.** `status.py files <name>` lists the tasks that touch a file. The densest overlaps, from the current repos:

| File group | Revisions that touch it | Note |
|---|---|---|
| `notes_01` (+slides, `examples_01`) | R09, R10 | Units/dimension intro lands here; Lab 1 hook |
| `notes_02`, `notes_03` (+slides) | R07, R09, R10 | `notes_02` already calls `solve_ivp` before numerics are taught; fix the tool order |
| `notes_14` (+slides, `examples_11`, `viz_numerical.qmd`, `apps/numerical.html`) | R07, R09, R10 | Split in two: first-order IVP methods move early; systems/`solve_ivp`/stiffness stay late |
| `notes_06`-`notes_08` (+slides, `examples_05/06`, `solutions_05-07`, `review_02`, `Handouts/LaplaceTransforms.tex`) | R06, R09 | Rewrite once |
| `notes_09`-`notes_11`, `examples_07/08`, `topics_08`, `Handouts/linear_algebra_2d.tex` | R08, R09, R10 | Linear algebra reconciles `topics_08` and the 2D handout |
| `notes_12`, `notes_13` (+slides) | R09, R10 | Modeling and units emphasis; Labs 4-5 |
| `index.qmd`, `Syllabus/MATH341Fall2026.tex` | R01, R03, R04, R10, R11 | Write once, after decisions are settled |
| `_quarto.yml`, `notes.qmd`, `examples.qmd`, `reviews.qmd` | R02, R07, R08, R10 | Navigation and index tables; do in one pass (D07) |
| `Exams/`, `PracticeBank/`, `practice_*.tex`, `timed_sets.tex` | R03, R05, R11 | Fall exam files contain bonus items and an extra-credit corrections sheet |
| `Homework/` | D02, R09, R10 | New `Homework/Spring2027/` set with units, interpretation and lab parts |

## 7. Just-in-time release schedule (targets; exam-based deadlines below use the decided exam dates)

Each unit has a **release checklist**: notes + slides, examples, practice items, homework, lab, review page, and (for the exam day) exam, solutions, study guide, formula sheet. Deadlines are measured back from the first class of the unit and from the exam.

| Release | Deadline | Contents |
|---|---|---|
| R-0 Syllabus | Jan 20 | Syllabus (qmd+tex), calendar (page, PDF, .ics), LMS ready |
| R-1 Unit 1 | Jan 22 | Notes 1-3 and numerics (`notes_02_r01`), Labs 1-2, HW1-2 and the phase-line practice set, units/interpretation conventions applied |
| Exam 1 kit | Feb 3 (2 weeks before Feb 17) | Exam, solutions, study guide, formula sheet, review page |
| R-2 Unit 2 | Feb 12 | Bifurcation part of Notes 3, `notes_03_r01`, `notes_03_r02`, Notes 4-5, HW3-HW4 |
| Exam 2 kit | Mar 2 (before and around Spring Break; exam Mar 16) | |
| R-3 Unit 3 | Mar 12 (Laplace) and Mar 24 (rewritten Notes 9) | Revised Laplace, linear algebra, HW |
| Exam 3 kit | Mar 30 (exam Apr 13) | |
| R-4 Unit 4 | Apr 9 | Notes 10-13, `notes_12_r01`, Labs 4-5 |
| Exam 4 kit | Apr 23 (exam May 7) | |
| Final kit | Apr 30 | Cumulative final, study guide, formula sheet, format sheet |

## 8. Git and deployment strategy

- Done 2026-12-19 (F01): both repos tagged `fall2026-final` (the Fall archive, Q34). **Web repo:** all Spring work on branch `spring2027-revisions`, merged to `main` at release (D11). **Tex repo:** no branch; Spring work on `main`, locally and on Overleaf (Q33), since nothing there is deployed and Overleaf syncs only with `main`. Sync rules: pull before and push after every local session; on Overleaf, pull from GitHub before editing and push after; never edit the same file in both places on the same day.
- The website appears to be deployed from committed output (`_site/` is tracked and the Colab links point into `_site/`), so a release needs a full re-render and a deliberate merge to `main` (task D11). Until then the live Fall site stays stable. Consider a Netlify branch deploy (or a frozen copy of the tag) to keep a Fall 2026 archive and to preview the Spring branch before merging.
- The LaTeX repo is canonical; the old gitignored `course_materials/` copy in the website repo has been deleted (Q11).
- Commit per task, message prefix = task ID (`R07.2: split notes_14 ...`). That makes `CHANGELOG.md` and `git log` agree.

## 9. Risks

| Risk | Effect | Mitigation |
|---|---|---|
| Moving numerics earlier changes exam 1 content and every later note's forward references | Broken cross-references, inconsistent tool introduction | Split `notes_14` (R07.1) and run link check; keep Fall filenames stable (Q6) |
| Four exams plus labs plus new notes overload the pre-semester window | Unit 3-4 materials slip | P4 is just-in-time with explicit deadlines; protect Exam kits first |
| Answer keys or exam solutions end up in the public repo or Colab links | Academic integrity | Keys stay in the LaTeX repo or private storage (R10.10) |
| Colab library versions differ from the pinned conda env (Python 3.14.x) | Labs fail for students | Test every lab in a fresh Colab runtime (R10.12); avoid exotic dependencies |
| Students without Google accounts or with Colab outages | Required labs become inaccessible | Document alternatives (local conda env, existing `apps/` HTML tools), see Q12 |
| Revision creep | Never finished | New ideas go to BACKLOG.md first; only promoted with a spec and a slot |

## 10. Global definition of done (every task)

1. Acceptance checks in its spec all pass.
2. `quarto render` of affected pages is warning-free; every affected `.tex` compiles with `latexmk` (LuaLaTeX).
3. Every printed answer is verified by computation (sympy/numpy), per the MATH 114 standard.
4. Notebooks run top-to-bottom in a fresh Colab runtime.
5. `scan_stale.sh` reports nothing new.
6. Every PDF and figure touched is legible in grayscale (Q31; `check_grayscale.py`).
7. Tracker row set to `done`, CHANGELOG line added, committed (web repo: on `spring2027-revisions`; tex repo: on `main`, Q33).
