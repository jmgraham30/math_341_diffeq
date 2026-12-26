# Backlog and Fall 2026 observations

Two purposes: (1) a parking lot for ideas so they do not derail current tasks; (2) a place to capture what you learn *now*, while Fall is running, so the redesign is evidence-based. Capturing observations costs minutes and changes nothing in the materials.

## A. Fall 2026 observations (add as they happen; date each)

Prompts worth answering for each unit:
- Pacing: planned vs actual class days per note. Where did you run out of time or skip things? (Feeds D01, the unit map.)
- Exam item analysis: which problems had low scores? Which errors recurred (algebra, units, sign, interpretation)? (Feeds R05, R09.)
- Homework: which problems took too long, were ambiguous, or did not teach what you intended? (Feeds D02.)
- Laplace (Notes 6-8): what confused students; what you improvised; what you would cut or add. (Feeds Q9 and R06.)
- Linear algebra gaps: what students did not know when systems started. (Feeds R08.)
- Modeling/units: where students could compute but could not interpret. (Feeds R09.)
- Computing: where code in notes was used or ignored; any Python/Colab problems students hit. (Feeds R10.)
- Attendance and engagement: patterns by week. (Feeds R11.)

| Date | Unit/File | Observation | Feeds |
|---|---|---|---|
| 2026-11-30 | All units | Student feedback: they want more examples/problems worked in lecture that resemble what appears on exams | R12, R05 |
| 2026-11-30 | Notes 8 (Laplace) | Instructor decision: convolution becomes an additional topic, not core | R06.7 |
| 2026-12-14 | Attendance | Many students late or absent; the 9:00 a.m. start is the suspected reason (cause not known) | R11, R02, BL-12 |
| 2026-12-14 | Exams (esp. Exam 2) | Exams too long for the 50-minute period; hope is that four exams fix it | R05 (timing rule), Q3 |
| 2026-12-14 | Phase lines, nullclines | Students not confident sketching graphs (phase lines for 1D dynamical systems, nullclines in the phase plane) | R13.10, R04, R05 |
| 2026-12-14 | Homework | Custom homework problems written out in full are preferable: textbook problems have typos, and textbook problems are better used as supplementary practice and in-class examples | Q30, D02 |
| 2026-12-19 | Pacing (all notes) | All Fall notes were covered with time left for some extra topics; class-day estimates are not under pressure from Fall pacing | D01 |
| 2026-12-19 | Laplace (Notes 6-8) | Students struggled to (1) choose the correct partial-fraction decomposition, (2) know when and how to apply the shift theorems, (3) write piecewise-defined functions as combinations of Heaviside functions | Q9, R06, R12 |
| 2026-12-19 | Eigenproblem (Notes 10) | Students struggled to find eigenvalues and eigenvectors, especially in the complex case | R08, R13, R12 |
| 2026-12-19 | Exam scores (aggregate, n = 25) | See RETRO_FALL2026.md. Exam 1 was the lowest exam for 13 of 25 students; Exam 2 scores include points added back through corrections, so they overstate first-attempt performance; no per-problem scores, so item analysis must come from the graded papers (F07) | R05, F07 |
| 2026-12-19 | Homework | Keep the 'For your amusement' jokes and the history-of-applications essays; revise the essays to reduce repetition and to highlight additional applications or extensions | D02, Q24 |
| 2026-12-21 | Pacing (all units) | Fall 2026 ended with about 6 extra days after all notes plus a couple of extra topics (compared with Fall 2016), suggesting some topics went too fast. Four exams use about 2 of those days (about 4 left). Target: about 2 extra days, with the reallocated time going to (a) more thorough numerics for first-order scalar IVPs, (b) more worked problems on Laplace transforms and (c) more on linear algebra, especially eigenvalues and eigenvectors | D01, R07, R06, R08, R12 |
| 2026-12-26 | Evaluations (all) | Fall evaluations: exams too long is the main complaint (about 6 comments); already addressed by four 40-minute exams. Details and the full theme table in RETRO_FALL2026.md | R05 |
| 2026-12-26 | Lectures | Students want the board work posted after class (called the most crucial part of lecture). More important in Spring, where exam-style examples are solved live at the board | Syllabus, R12 |
| 2026-12-26 | Practice volume | Practice problems, study guides and the problem-type list before exams were praised repeatedly; Spring per-exam practice is far smaller than Fall's. R05.8 moved from Apr 30 to Feb 5; problem-type box added to the study guides | R05.8, R05 |
| 2026-12-26 | Office hours | Engineering majors (a large share of the class) could not make the office-hour slots because of core classes | Syllabus, R01 |
| 2026-12-26 | Examples vs. homework | A class example was simple but the assigned problem needed a technique not shown; check that each HW technique appears in a worked example first | R14, D02 |
| 2026-12-26 | Slides | One student found the slides cluttered and was unsure what to write; check slide density, and say that slides are posted | R07, R08 |
| 2026-12-26 | Participation | Lowest top-box share on the evaluations; the question cards handed out in class were praised: keep them | R11 |
| 2026-12-26 | Corrections | Fall's Exam 2 corrections were praised; Spring has none (Q5): explain the reason on day 1 | Q5, R01 |
| 2026-12-21 | Laplace audit | R06.1 findings in AUDIT_LAPLACE.md | R06.2 |
| 2026-12-21 | Convolution (Fall Notes 8) | Took about 1.5 class days in Fall; that time is available for Laplace worked problems once convolution becomes an additional topic | D01, R06.2 |

## B. Idea backlog (not yet promoted to a spec)

Template: `BL-nn | idea | why | rough size (S/M/L) | related task | status (new/promoted/rejected)`.

| ID | Idea | Why | Size | Related | Status |
|---|---|---|---|---|---|
| BL-01 | Linear algebra readiness quiz (self-scoring, like MATH 114's diagnostic) | Students arrive with uneven linear algebra; calibrates R08 | M | R08 | new |
| BL-02 | Calculus readiness diagnostic for DE (integration techniques, Taylor series) | `calc_review.qmd` exists but is passive | M | R01 | new |
| BL-03 | Renumber notes files cleanly in summer 2027 | Consequence of Q6 option 2 | L | Q6 | new |
| BL-04 | Make-up exam alternate forms for each exam | Four exams means more make-ups | M | R05 | new |
| BL-05 | "Interpretation bank": short context-interpretation prompts reusable on homework and exams | Supports R09 | M | R09 | new |
| BL-06 | Add predict-first prompts with collapsible answers to notes | Matches MATH 114 style | M | R09 | new |
| BL-07 | Per-unit "skills checklist" students can self-assess against | Natural extension of R04 | S | R04 | new |
| BL-08 | Autograding checks inside lab notebooks (assert-based self-checks, no keys exposed) | Reduces grading load for R10 | M | R10 | new |
| BL-09 | Unify LaTeX preamble/styles across 341 and 114 (`Styles/exam.sty`) | 114 repo already has `Styles/` | M | R05 | new |
| BL-10 | Video links with key moments (like MATH 114 `videos.qmd`) | Optional resource | M | R15 | promoted (Q28) |
| BL-11 | Sketching practice set: short, ungraded or low-stakes phase-line and nullcline sketching drills (hand sketch, then check with the app or lab) | Students are not confident sketching graphs | M | R13.10 | new |
| BL-12 | Late-arrival-tolerant class opening: first five minutes hold a low-stakes warm-up, with key announcements repeated or posted, so lateness costs little; check how the A&P lateness deduction is worded | 9:00 a.m. lateness and absence problem | S | R11, R02 | new |
| BL-13 | Lab 6: a DE model-project lab or Laplace transforms with SymPy (dropped from Spring 2027, 2026-12-21) | R10.1 decision | M | R10 | deferred |
| BL-14 | Fall 2026 exam item analysis (parked by F07, 2026-12-26): no per-problem scores exist, and Spring's exams are new. For next cycle, write per-problem class means (no student data) into each Spring exam kit while grading | Makes item analysis free next cycle; fits R12.6 | S | R05, R12.6 | parked |
| BL-15 | Homework data review (parked by F07): Fall has no per-set scores. Spring's Brightspace has HW1-HW10 as separate items, so review completion and late use per set in summer 2027 | Shows which sets are too long | S | D02, D09 | parked |
| BL-16 | Downstream-course feedback (parked by F07): none received for Fall 2026. Ask the instructors of follow-on courses in summer 2027 | Checks what later courses need | S | - | parked |

## C. Rejected / deferred ideas (keep so they are not re-proposed)

| ID | Idea | Reason |
|---|---|---|
| | | |
