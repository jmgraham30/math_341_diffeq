# Changelog (Spring 2027 revisions)

One line per finished task: date | task ID | what changed | repo@commit.
`status.py done <ID> "note"` appends here automatically.

| Date | Task | What changed | Commit |
|---|---|---|---|
| 2026-11-30 | PLAN | Planning folder created (no course materials changed) | |
| 2026-11-30 | F05 | course_materials/ deleted by instructor; LaTeX repo canonical | |
| 2026-12-14 | R14 | Key examples pages added to the plan (Q27) | |
| 2026-12-14 | R15 | Videos page with timestamps added to the plan (Q28) | |
| 2026-12-19 | F01 | Tag fall2026-final; web branch; Fall archive: Tagged fall2026-final in both repos (web a0f7677, tex 52c18ba); web branch spring2027-revisions; tex stays on main (Q33); Fall archive = tag (Q34) | |
| 2026-12-19 | F03 | Fall 2026 retrospective: pacing, exam item analysis, HW pain points, Laplace/LA/: Retrospective written (RETRO_FALL2026.md, BACKLOG section A); Q9, Q22, Q23 decided; Q24 partial | |
| 2026-12-19 | F04 | Resolve remaining decisions in DECISIONS.md (only Q9 observations, Q17 marker de: All P1-blocking decisions settled (Q9, Q22, Q23, Q24, Q29, Q33, Q34); Q17 label detail non-blocking | |
| 2026-12-21 | R06.1 | Audit Laplace materials against Fall observations; list concrete defects (needs : Audit in AUDIT_LAPLACE.md | |
| 2026-12-21 | R06.2 | Choose new Laplace structure and update unit map inputs: Structure approved (AUDIT_LAPLACE.md sec. 8); Q35 names | |
| 2026-12-21 | D01 | Course sequence v2: section-by-section day-by-day map using the decided exam dat: SEQUENCE.md approved; Q7 amended (bifurcation to Exam 2); Q36 homework rule, 10 sets | |
| 2026-12-21 | F02 | Write _COURSE-NOTES.md handoff for MATH 341 (scope, pedagogy, conventions, tooli: _COURSE-NOTES.md written, identical in both repos | |
| 2026-12-21 | R02.1 | Port calendar tooling from MATH 114 (schedule/build_calendar.py, calendar.yml) a: schedule/build_calendar.py ported and adapted (notes keys, hw sets with Q36 check, grayscale PDF) | |
| 2026-12-21 | R02.2 | Fill calendar.yml segments from SEQUENCE.md with the decided exam dates; build; : calendar.yml filled from SEQUENCE.md; build has no warnings; exams on fixed dates | |
| 2026-12-21 | R04.1 | Draft skills list: 6-8 course-level and 3-5 per-unit skills with IDs: SKILLS.md approved: C1-C8, 21 unit skills (S3.6 split out); outcomes table unchanged | |
| 2026-12-21 | R03.1 | Exam coverage map (Q7 decided) and dates (Q2 decided: Feb 17, Mar 16, Apr 13, Ma: Exam coverage table in SEQUENCE.md | |
| 2026-12-21 | R03.2 | Grading policy text: exams 65 (20/20/15/10), final 20, HW 10 incl. required labs: approved in SYLLABUS_TEXT.md (Q37) | |
| 2026-12-21 | R03.3 | Draft exam-and-homework policy text: make-up, calculator, review days, mid-semes: approved in SYLLABUS_TEXT.md (Q37) | |
| 2026-12-21 | R03.4 | Draft final-exam statement: cumulative coverage and weighting: approved in SYLLABUS_TEXT.md (Q37) | |
| 2026-12-21 | R11.1 | Turn decided A&P scheme (+3 points, weekly scoring) into exact syllabus language: approved in SYLLABUS_TEXT.md (Q37) | |
| 2026-12-21 | R11.2 | Draft A&P policy text, stating it is the only extra credit: approved in SYLLABUS_TEXT.md (Q37) | |
| 2026-12-21 | R07.1 | Design the split of notes_14 (decided: Part A = 6.2 after linear first-order, as: NUMERICS_SPLIT.md approved; notes_14 stub decided | |
| 2026-12-21 | R09.1 | Conventions for units, dimension checks, interpretation boxes, plot labels; add : Conventions approved; CSS in styles.css and slides.css; checklist in _COURSE-NOTES.md | |
| 2026-12-21 | R12.1 | Define exam-style example standard and marker (length, time, units/interpretatio: EXAM_STYLE.md approved; CSS added; collapsed solutions | |
| 2026-12-21 | R10.1 | Notebook architecture: notebooks/ folder, naming, Colab URL pattern (Q13); submi: LABS_ARCHITECTURE.md approved | |
| 2026-12-21 | F06 | Grayscale-safe output (Q31): shared matplotlib style, LaTeX print settings, chec: styles/diffeq_gray.mplstyle + diffeq_plot.py; tools/check_grayscale.py (flags Fall Exam 1 colored links); tex Styles/diffeq341print.sty; slope-field test reads in grayscale | |
| 2026-12-21 | R07.2 | Create notes_02_r01 from notes_14 Part A (6.2: Euler, improved Euler/RK2, RK4, e: notes_02_r01.qmd written; all numbers verified; code runs; grayscale clean; style fallback for Colab | |
| 2026-12-21 | R07.3 | Slides for numerics Part A and trimmed Part B: notes_02_r01_slides.qmd; notes_12_r01_slides.qmd moved from notes_14_slides | |
| 2026-12-21 | R07.4 | Split examples_11; reposition viz_numerical and apps/numerical.html in nav: examples_02_r01 created (Ex. 1, 3 moved + 3 new); examples_11 trimmed and renumbered; app links kept | |
| 2026-12-21 | R07.8 | Sidebar, notes.qmd index, Colab table for the new numerics notes; replace notes_: sidebar, notes.qmd, examples.qmd, Colab tables; notes_14 stub | |
| 2026-12-21 | R10.2 | Lab notebook template (goals, skill IDs, setup, save-a-copy, self-checks, interp: Labs built from tex Labs/build_labs.py; student notebooks in web notebooks/; keys in tex Labs/Keys; Run-all tested (student and key); fresh-Colab test pending | |
| 2026-12-21 | R10.3 | Lab 1: slope fields and solution curves: Labs built from tex Labs/build_labs.py; student notebooks in web notebooks/; keys in tex Labs/Keys; Run-all tested (student and key); fresh-Colab test pending | |
| 2026-12-21 | R10.4 | Lab 2: numerical methods for first-order IVPs: Labs built from tex Labs/build_labs.py; student notebooks in web notebooks/; keys in tex Labs/Keys; Run-all tested (student and key); fresh-Colab test pending | |
| 2026-12-21 | R10.9 | Student guide page labs.qmd (open, save, run, submit, troubleshoot, offline fall: Labs built from tex Labs/build_labs.py; student notebooks in web notebooks/; keys in tex Labs/Keys; Run-all tested (student and key); fresh-Colab test pending | |
| 2026-12-21 | R10.10 | Answer-key notebooks stored privately (not in public repo): Labs built from tex Labs/build_labs.py; student notebooks in web notebooks/; keys in tex Labs/Keys; Run-all tested (student and key); fresh-Colab test pending | |
| 2026-12-21 | R09.6 | Promote topics_01 essentials (dimensions, units, consistency) into Notes 1 core: Units section in Notes 1 from topics_01 essentials | |
| 2026-12-21 | R12.2 | Unit 1: add exam-style worked examples (verified, skill-tagged, time-estimated) : Unit 1 exam-style problems: Notes 1 (2), Notes 2 (5), Notes 2.5 (3), Notes 3 (2 S1.5 + 1 S2.1); notes and slides | |
| 2026-12-21 | R13.10 | Graph-sketching support (Fall observation): checklist boxes for phase lines and : Sketching checklists (phase line, solution curves, bifurcation diagram) in Notes 3 and slides | |
| 2026-12-21 | R07.5 | Notes_02 uses solve_ivp before numerics: label as black box with forward referen: solve_ivp labeled as numerical solver with pointer to Notes 2.5 in Notes 1-3 | |
| 2026-12-21 | D02.1 | Homework HW1-HW2 (due Feb 5, 12) and phase-line practice set (Q36): Fall HW01-HW: HW1, HW2, phase-line practice set + private answer keys; answers verified; compiled (fonts checked on a default-font copy) | |
| 2026-12-21 | R01.5 | Quick Reference box content list (class, office hours, contact, textbook, grade,: Quick Reference callout in index.qmd | |
| 2026-12-21 | R10.11 | Draft syllabus text: labs required within homework sets, computing requirement, : Computing and Labs section in index.qmd (from SYLLABUS_TEXT.md) | |
| 2026-12-21 | R11.2 | Draft A&P policy text, stating it is the only extra credit: A&P section in index.qmd | |
| 2026-12-21 | R01.2 | Syllabus tex mirroring index.qmd (review): Syllabus/MATH341Spring2027.tex generated from index.qmd by Syllabus/build/make_syllabus.py (pandoc); grayscale via diffeq341print; compiled on a default-font copy (15 pp.); LuaLaTeX compile on the Mac pending | |
| 2026-12-21 | R05.9 | exam_tags.py: extract private LaTeX comment tags to CSV; check every problem is : exam_tags.py in tex Exams/Spring2027: tags, points, time rule, skill coverage, leak check on PDFs and web review pages; tested with a planted untagged part | |
| 2026-12-21 | R07.7 | Homework and practice items for numerics (Euler by hand, error, order): Covered by HW2 (Euler and modified Euler by hand, error table, order of convergence) and Exam 1 study-guide practice 8-9 | |
| 2026-12-21 | R05.1 | Exam blueprint (review): timing rule (100 pts, 5-6 problems, at most 40 estimated student-minutes), content rules, private tag format and vocabulary, Exam 1 plan, Exams 2-4 point targets; in the private tex repo at Exams/Spring2027/BLUEPRINT.md (not in this public repo) | |
| 2026-12-21 | R05.2 | Exam tooling (review): tex Styles/exam341.sty (114 port, grayscale, joke box, no bonus), Exams/Spring2027/build_exams.py, make_exam_figs.py, verify_exams.py; LuaLaTeX build on the Mac pending | |
| 2026-12-21 | R05.3 | Exam 1 kit (doing): exam + key, formula sheet, study guide drafted in tex Exams/Spring2027/Exam01; answers verified; tags checked; review page and timed pass still to do | |
| 2026-12-21 | R05.1 | Exam blueprint: skills x item types x points per exam; define the private commen: Blueprint approved (Q38); private file tex Exams/Spring2027/BLUEPRINT.md | |
| 2026-12-21 | R05.2 | Exam tooling: extend PracticeBank/tools or port 114 build_exams/verify_exams; cr: exam341.sty, build_exams.py, make_exam_figs.py, verify_exams.py; LuaLaTeX build on the Mac clean; no poppler needed | |
| 2026-12-21 | R05.3 | Exam 1 kit (review): Exam 1 review page (review_01.qmd: 20 problems by skill + sample exam, answers verified in tex verify_exams.py); study guide and formula sheet posted in downloads/ and linked from reviews.qmd; timed pass and quarto render check pending | |
| 2026-12-21 | R13.1 | Notes 1 restructure: keep first-order applications; add independent/dependent va: Done in the Notes 1 revision (2026-12-21): first-order applications only; variables vs parameters and units section; Newton/oscillators/RLC and predator-prey/Hamilton moved to moved_content/notes_01_moved_2026-12-21.md for notes_03_r02 (R13.4) and the notes_09 rewrite (R08.2); slides match | |
| 2026-12-21 | R13.2 | Extra examples for separable equations (especially IVPs) in notes_02 and slides: Notes 2: Example 6b (separable IVP, interval of existence) and two separable exam-style problems (IVP, drug half-life); slides carry the IVP and exam-style statements; answers verified | |
| 2026-12-21 | R11.3 | Remove other extra-credit mechanisms: no corrections sheet, no exam bonus items;: Scan of Spring files clean (mentions only state the policy); exam checklist in tex BLUEPRINT.md and _COURSE-NOTES.md | |
| 2026-12-21 | R09.7 | Homework and exam templates: interpretation-with-units part and rubric line: HW1/HW2 have the interpret-with-units part; Exam 1 has interpretation parts and rubric lines; exam_tags.py now requires an interpretation part on every exam; writing checklist in _COURSE-NOTES.md | |
| 2026-12-21 | R09.2 | Apply conventions to Notes 1-3 (+slides, examples_01-02, topics_01 essentials in: examples_01: app-adoption context with hidden-rate units check, chemistry example (units of k, varying half-life), grayscale figure; examples_02: x(t) notation, Example 1 error fixed (x' = x + t, straight-line solution repels), Example 2 note fixed and interval of existence added, units check and interpretation for cooling, harvesting and RL circuit, grayscale figures; all code runs | |
| 2026-12-21 | R02.4 | Week-level dates on notes and slides from calendar.yml (Q32): extend builder, re: build_calendar.py --note-dates writes week-level dates into all notes pages and slide decks (long notes labeled Taught); --check-dates (also in scan_stale.sh) flags out-of-date lines and unscheduled files; dates_skip for the notes_14 stub | |
| 2026-12-21 | R13.3 | New notes_03_r01: existence and uniqueness for first-order IVPs (empty-bucket/To: notes_03_r01 + slides: draining bucket (Torricelli) forward and backward, theorem with continuity of f and df/dx (existence from f in one remark), 4 examples, uniqueness and equilibria, 2 exam-style S2.2 problems; verified; rendered with Quarto 1.6 (dates, boxes, citation, figure) | |
| 2026-12-21 | R13.4 | New notes_03_r02: second-order motivation: Newton's laws, Euler-Lagrange (moved : notes_03_r02 + slides: phenomenon first (oscillator tool), why second order, Newton as a recipe (mx''+bx'+kx=0, units), SHO and period, Euler-Lagrange energy route, damping (gamma, omega0), nondimensionalization to u''+2 zeta u'+u=0, RLC and oral-drug disguises (zeta>=1), 2 exam-style S2.3; verified; rendered with Quarto 1.6 | |
| 2026-12-21 | R13.5 | Notes 4: add reminder of notations for the second derivative and linear vs nonli: Notes 4 notation reminder (x'', xddot, d2x/dt2; linear vs nonlinear; homogeneous), notes and slides | |
| 2026-12-21 | R09.3 | Apply conventions to Notes 4-5 (+slides, examples_03-04, topics_05) [Notes 4-5 +: Notes 4-5 + slides; examples_03 (notation note, links, critical/negative damping, forcing and resonance interpretation, units check) and examples_04 (notation note, link to Notes 5); topics_05 (pointer to core notes, grayscale, gamma_m clarified, title glyph fix); all answers verified by substitution; grayscale clean; rendered | |
| 2026-12-21 | R12.3 | Unit 2: add exam-style worked examples (verified, skill-tagged, time-estimated) : Unit 2 exam-style: S2.1 x2 (Notes 3: harvesting saddle-node, SIS transcritical), S2.2 x2 (Notes 3.5), S2.3 x2 (Notes 3.6), S2.4 x2 (Notes 4), S2.5 x4 (Notes 4, Notes 5); verified; Notes 5 VoP item changed to e^t/t^2 so it differs from examples_04 | |
| 2026-12-21 | D02.2 | Homework HW3-HW4 (due Feb 26, Mar 12; Q36): bifurcation, reduced Fall HW11 (exis: HW03/HW04Spring2027.tex + private answer keys in tex Homework/Spring2027; all answers checked by verify_hw03_04.py; HW4 essay attributes Tacoma to aeroelastic flutter | tex 7b3ff5e |
| 2026-12-21 | R05.3 | Exam 1 kit: exam, solutions (verified), study guide, formula sheet, review page: Exam 1 kit approved by instructor 2026-12-21 | |
| 2026-12-21 | R05.4 | Exam 2 kit: Exam 2 kit: exam + key, formula sheet, study guide (tex); review_02.qmd rebuilt as Exam 2 review; Laplace summary kept as laplace_summary.qmd; all answers in verify_exams.py | |
| 2026-12-22 | D04.1 | review_01 and reviews.qmd for four-exam structure: Covered by the Exam 1 and Exam 2 review pages and the reviews.qmd exam table (R05.3, R05.4) | |
| 2026-12-22 | R08.1 | Linear algebra scope: DECIDED 2x2 only, inside the Notes 9 rewrite (matrix produ: Decision recorded (2x2 only); carried out in the Notes 9 rewrite (R08) | |
| 2026-12-22 | R15.1 | Inventory existing videos from the 14 notes files and design the videos page (se: Inventory (videos_inventory.csv) and design (VIDEOS_DESIGN.md); decisions recorded 2026-12-22 | |
| 2026-12-22 | R14.1 | Key examples design: entry template, data schema (key_examples.yml), PDF approac: Design and schema (KEY_EXAMPLES_DESIGN.md); decisions recorded 2026-12-22 | |
