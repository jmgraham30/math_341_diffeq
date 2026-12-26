# MATH 341 Differential Equations (Spring 2027): course notes

Instructor: Jason M. Graham, University of Scranton. This file records the conventions, deliberate choices and known quirks behind the two MATH 341 repos, so that new work (a note page, a lab, an exam) stays consistent without asking. Read it first, then the repo itself. The planning folder `_revisions_spring2027/` lives in the private tex repo (moved from the web repo on 2026-12-26). Decisions and their reasons live in `_revisions_spring2027/DECISIONS.md`; the day-by-day map is `_revisions_spring2027/SEQUENCE.md`.

This file is kept **identical in both repos** (`math_341_diffeq/_COURSE-NOTES.md` and `math_341_diffeq_tex/_COURSE-NOTES.md`). When you edit one, copy it to the other.

## 1. Course scope

- **Textbook:** Logan, *A First Course in Differential Equations*, 3rd ed. Notes supplement the book; they do not replace it.
- **Meetings:** MTWF 9:00-9:50 a.m., LSC 329 (50-minute classes). Classes Wed Jan 27 to Fri May 14, 2027; Spring Break Feb 27-Mar 7; Easter Break Mar 25-29.
- **Exams:** four in-class exams, each preceded by a review day: Wed Feb 17, Tue Mar 16, Tue Apr 13, Fri May 7. No exam in the last week of classes. A cumulative final falls in the May 17-21 window (date not posted yet).
- **Exam coverage:**
  - Exam 1: Notes 1-2, numerics A (`notes_02_r01`), Notes 3 phase lines and stability.
  - Exam 2: bifurcation (end of Notes 3), existence and uniqueness (`notes_03_r01`), second-order motivation (`notes_03_r02`), Notes 4-5.
  - Exam 3: Laplace (Notes 6-8), systems motivation and 2x2 linear algebra (Notes 9).
  - Exam 4: Notes 10-13, with numerics for systems (`notes_12_r01`).
- **Out of the required sequence:** convolution (additional topic `topics_06_r01`); exact equations (additional topic `topics_02_r01`); the method of elimination; Logan 4.6, 5.2, 5.4, 5.5, 2.4.1 and 2.5-2.6; Lipschitz conditions (existence and uniqueness uses continuity of the partial derivative only); linear algebra beyond 2x2 and the matrix exponential. Never write required problems that need these.
- **Grading:** exams 65% (best first: 20/20/15/10), final 20%, homework 10% (labs are part of homework), DE model project 5%. Homework and labs are graded for completion. Attendance and participation are the only extra credit (up to +3 points). There are no exam corrections, no bonus problems and no lab resubmission.
- **Exam aids (Q37):** a non-programmable scientific calculator is allowed (Fall policy kept); a formula sheet is attached to each exam and posted in advance; no other notes. The final weights the four units roughly equally. Late homework follows MATH 114's policy.

## 2. Pedagogy (deliberate; do not undo)

- **Worked examples stay in the slides and long-form notes** (unlike MATH 114). Exam-style examples, about one per class day, carry a label with the skill ID and a time estimate; their solutions are collapsed in the notes (R12, Q17).
- **Applied, but not physics-gated (Q26):**
  - lead with the phenomenon;
  - physics comes as a recipe (at most a page of derivation);
  - every unit has non-physics models (populations, mixing, cooling, drug dosing, finance);
  - study parameters and units before solving;
  - use dimensional analysis as a self-check;
  - exam and homework setups are self-contained;
  - the syllabus says no physics background is assumed.
- **Units and interpretation (R09; `_revisions_spring2027/UNITS_CONVENTIONS.md`):** units upright with a thin space (`$0.2\,\mathrm{min}^{-1}$`), dimensions `$\mathsf{M},\mathsf{L},\mathsf{T},\Theta$` with `$[k]=\mathsf{T}^{-1}$`. Every model in notes, slides and examples has: (1) the phenomenon first; (2) a variables-and-parameters table (symbol, meaning, units, dimension); (3) a Units check box; (4) parameters and time scales discussed before solving; (5) a "What does this mean?" box with numbers and units; (6) axes labeled with quantity, symbol and unit ("Time $t$ (h)"). Each unit has non-physics models (Unit 1 includes a savings or loan balance). Every homework set ends with an "Interpret in context, with units" part; every exam has a modeling or interpretation item.
- **Python is used actively:** labs are Colab notebooks run from the public repo (`notebooks/`), submitted as PDF with outputs plus the `.ipynb`.
- **Homework problems are written out in full** (Logan's exercises have typos); textbook exercises become a supplementary list. Keep the "For your amusement" joke and the history-of-applications essay in each set (revise the essays to cut repetition and add applications).
- **A Friday homework set covers material taught through the Wednesday before it.** Nothing is collected right after an exam (Q36).
- **Exams fit a 50-minute class.** Fall exams, especially Exam 2, ran long; the timing rule is in SPECS R05. Every Spring exam cover has a printed joke (`_revisions_spring2027/EXAM_JOKES.md`) and follows MATH 114's cover (title block, score table, joke box). There is no cartoon and no feedback page.
- **Laplace names (Q35):** "shift property" (e^{at}f(t) <-> F(s-a)) and "switching property" (H(t-a)f(t-a) <-> e^{-as}F(s)) everywhere. "First/second shifting theorem" is mentioned once, in Notes 6.
- **Verify every printed answer by computation** (sympy/numpy), not by eye; cross-check answer keys independently.

## 3. Website repo (`math_341_diffeq`, public; live at https://math341diffeq.netlify.app/)

- `index.qmd`: home page and syllabus (schedule, dates, policies, AI-use policy).
- `notes_NN.qmd` (long form) and `notes_NN_slides.qmd` (revealjs deck) for Notes 1-14. **Naming (Q6):** keep `notes_NN` filenames; new material inserted in the sequence is `notes_NN_rMM` (and `_slides`, `examples_NN_rMM`, `topics_NN_rMM`). Clean renumbering is deferred to summer 2027. Fall `notes_14` (numerics) is split into `notes_02_r01` (first-order IVPs) and `notes_12_r01` (systems). Inserted notes are titled by position: `notes_02_r01` = "Notes 2.5", `notes_03_r01` = "Notes 3.5", `notes_03_r02` = "Notes 3.6", `notes_12_r01` = "Notes 12.5" (slides: "MATH 341 — Notes 2.5"). `notes_14` is a stub page pointing to 2.5 and 12.5. Content moved out of a notes file is kept in `_revisions_spring2027/moved_content/` until it is reused.
- `examples_NN.qmd`: worked examples, each with "By Hand" and "Using SymPy" parts.
- `topics_NN.qmd`: additional topics (not examined unless stated).
- `review_NN.qmd`, `reviews.qmd`: exam reviews.
- `solutions_NN.qmd`: public selected homework solutions. Answer-key notebooks and exam solutions **never** go in this repo (they live in the private tex repo).
- `apps/*.html` with wrapper pages (`slopefield.qmd`, `oscillator.qmd`, `viz_numerical.qmd`, `phaseplane.qmd`, `lorenz.qmd`), listed under `project: resources` in `_quarto.yml`.
- `notes.qmd`, `examples.qmd`, `topics.qmd`: index pages; the sidebars in `_quarto.yml` list every page, so add new pages there too.
- `python_scripts/` holds code extracted from the pages by `extract_python.py`.
- `_site/` is committed and deployed by Netlify; `_freeze/` is created by `freeze: auto`.
- The planning system (tracker, specs, decisions) is `_revisions_spring2027/` in the private tex repo, not here; `.gitignore` keeps it out of this repo. The videos page data is `tools/videos_inventory.csv`.
- `calendar.qmd` (navbar "Calendar") includes `_calendar-body.md`, which `schedule/build_calendar.py` generates from `schedule/calendar.yml` together with `downloads/MATH341_Spring2027_Calendar.{ics,pdf}` and the tex copy `Calendar/Spring2027/` in the tex repo. Edit only `calendar.yml`, then run `python3 schedule/build_calendar.py --pdf` (needs PyYAML and xelatex) and re-render. Each day names its notes file (`notes:`) and the homework set that covers it (`hw:`); the build warns if a set includes a topic taught less than two days before it is due (Q36). Snow day: add the date under `cancelled` and rebuild.
- Planned: `notebooks/` (labs, Q13), `videos.qmd` (R15), key-examples pages (R14).

## 4. LaTeX repo (`math_341_diffeq_tex`, private)

- `Exams/<Term>/ExamNN/`: exam, study guide and formula sheet. Spring 2027 goes in `Exams/Spring2027/`.
- `Homework/<Term>/HWnn<Term>.tex` (with `_AnswerKey` versions). Spring 2027 goes in `Homework/Spring2027/`.
- `PracticeBank/`: the Fall fragments `uNsM_{problems,answers,solutions}.tex` (by Fall unit and section), `make_drills.py`, `times.json` (timing data). **Spring 2027 bank:** `PracticeBank/tools/make_bank_spring.py` assembles `PracticeBank/Spring2027/MATH341_Spring2027_PracticeBank*.tex` by exam unit and skill from those fragments and the new or re-cut ones in `PracticeBank/Spring2027/`, and `--pdf` copies the PDFs to the web repo's `downloads/`. The Fall root files (`practice_bank*.tex`, `timed_sets.tex`, `practice_finals.tex`) are Fall artifacts; the Fall drill packet is retired to `PracticeBank/Fall2026/`.
- Also `Handouts/` (Laplace table, 2D linear algebra, trace-determinant plane, cheat sheet), `Syllabus/`, `ModelProject/`, `Figures/`, and `topics_details.md` (the instructor's topic blueprint).
- **Build:** LuaLaTeX via `latexmkrc`, run from the repo root so relative paths such as `Figures/...` resolve, e.g. `latexmk Exams/Spring2027/Exam01/....tex`.
- **Exams (R05, Q38):** `Exams/Spring2027/` holds the private `BLUEPRINT.md` (size and timing rule, content rules, tag format), `Styles/exam341.sty` (114-style cover with joke box; grayscale), and the tools: `make_exam_figs.py` (figures into `Figures/exams2027/`), `build_exams.py NN` (exam + key, formula sheet, study guide), `verify_exams.py` (rechecks every answer, including the public review pages), `exam_tags.py` (tags, points, time, skill coverage, leak check). One source per exam builds the exam and the key (`\KEY`); a make-up Form B (`\AB{..}{..}`) only when needed.
- **Exam tags (Q29, Q38):** a private comment directly above every scorable part, `% ASSESS | problem=4b | type=computation | skills=S1.3,C2 | time=6`. Tag text must never appear in a compiled PDF or in the public repo; nothing that reveals an exam's content goes in the public repo.

## 5. Style conventions

- **Notes header:** `title: "Notes N"`, a descriptive `subtitle`, `jupyter: diffeq_py`, `bibliography: diffeq_bib.bib`, `execute: {warning: false, error: false}`. A first code cell (`code-fold: true`) imports numpy, sympy, matplotlib, scipy and sets `figure.dpi = 150` with top and right spines off.
- **Slides header:** revealjs, theme `moon`, `slide-number`, `smaller`, `scrollable`, `code-fold`, `embed-resources: true`, a footer "MATH 341 Differential Equations — Notes N", and license CC BY-NC-SA 4.0. The setup chunk is `echo: false`.
- **Page endings:** References (`@logan2015first`), Session Info, and Reuse (CC BY-NC-SA 4.0 badge). "Relevant Videos" sections are being replaced by the videos page (R15).
- **Callouts:** only Quarto's built-in ones: `.callout-important` (definitions, theorems, key formulas), `.callout-tip` (strategies, common mistakes), `.callout-note` (context, cross-references, reading time). Two custom boxes (R09.1): `::: {.check-box}` starting **Units check.** (solid left border) and `::: {.interpret-box}` starting **What does this mean?** (dashed border), styled in `styles.css` and, for decks, `slides.css` (add `css: slides.css` to a deck's revealjs format when the deck is next edited). Exam-style examples (R12.1, `_revisions_spring2027/EXAM_STYLE.md`) use `::: {.exam-style}` (double border) starting with the line **Exam-style** · S1.4 · about 6 min: one skill, 4-10 minutes by hand with the exam aids, self-contained, at most three parts, never copied from a real exam, answers verified. About one per class day and at least two per skill before its exam. Slides show the statement only (solved live); the long-form notes follow it with the full solution in a collapsed callout titled "Show the solution". "Your turn" problems only on worked-problems and review days.
- **Figures must be legible in grayscale** (Q31; the instructor prints in black and white). Fall figures use named colors (steelblue, crimson, seagreen, darkorange) told apart by color alone. For every new or edited figure (F06):
  - in notes, after the imports: `from styles.diffeq_plot import use_style, label_line, slope_field, EXACT, APPROX, EQ_STYLE` and `use_style()`. The style (`styles/diffeq_gray.mplstyle`) cycles Okabe-Ito colors *together with* line styles (solid, dashed, dotted, dash-dot), so curves differ in print; `EXACT`, `APPROX`, `EQ_STYLE` fix the look of exact solutions, numerical approximations and equilibria; `label_line` writes labels on the curves (prefer it to color-keyed legends); `slope_field` draws a gray field that does not disturb the line-style cycle; colormaps default to `cividis`.
  - The website exports each notes page as a Colab notebook, where `styles/` does not exist: the setup cell wraps the import in `try/except ImportError` and downloads the two style files from the repo's `main` branch (see `notes_02_r01.qmd`). Copy that block into every notes page that uses the helpers. Slide decks need no fallback.
  - Colab labs inline the same settings in their setup cell instead.
  - LaTeX: `\usepackage{Styles/diffeq341print}` early in the preamble (tex repo) turns all colors gray and links black.
  - Check: `python3 tools/check_grayscale.py <files or folders>` writes grayscale previews of PDFs and images to `_grayscale_previews/` (gitignored; needs `pdftoppm`, macOS `brew install poppler`, and Pillow) and flags colored text, colored links, light colors and color-only curves. Look at the previews before printing.
- **Writing checklist (R09.7, R11.3, Q26, Q38).** Every homework set has a required part *Interpret in context, with units* (state what the result means, with units). Every exam: 100 points in 5-6 problems, at most 40 estimated student-minutes; at least one `interpretation` part (checked by `exam_tags.py`); at least half of the application problems non-physics; setups self-contained (every symbol and unit defined); answer keys carry a rubric line for each part, including units where a problem has them; no bonus problems, no corrections for points, no feedback questionnaire, no cartoon; a printed joke on the cover (`EXAM_JOKES.md`); answers machine-checked; figures grayscale.
- **Week labels (Q32, R02.4):** every notes page and slide deck has a `date:` line with the week it is taught ("Week of Feb 8"; "(continues the following week)" when a section runs into a second week), written by `python3 schedule/build_calendar.py --note-dates` from `calendar.yml`; long-form notes show it as "Taught". The builder writes the Monday of the week as a real date plus a `date-format` with the words in [brackets] (`date: 2027-02-08`, `date-format: "[Week of] MMM D"`): Quarto parses `date:`, and a plain string such as "Week of Jan 25" comes out as January 25, 2001. Never edit these date lines by hand: change `calendar.yml` and rerun. `--check-dates` (also run by `scan_stale.sh`) reports out-of-date lines and notes files not on the calendar; `dates_skip` in `calendar.yml` lists files that are off the calendar on purpose (the `notes_14` stub). A new notes file gets its date the first time the builder runs after it is created.
- **Quarto rules:** a 3-colon fence cannot nest inside another 3-colon fence (use 4+ colons outside). Figure alt text must avoid double quotes, backslashes and dollar signs. Use `$...$` and `$$...$$`; in raw HTML use `\( \)`.
- **Code in notes:** `solve_ivp` appears in folded figure code before numerics are taught. Add a one-line comment pointing to `notes_02_r01` when a file is next edited; do not teach it in the prose before then.

## 6. Tooling and workflow

- **Python:** conda env `diffeq_py` (`diffeq_py_environment.yml`; README lists pinned versions, Python 3.14).
- **Site:** `quarto render`, then commit `_site/` to deploy. `freeze: auto` is set, but the first full render that creates `_freeze/` has not been done yet. A page loads MathJax only if it has markdown math.
- **Colab link pattern:** `https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/notebooks/<file>.ipynb` (students use Save a copy). Test every lab in a fresh Colab runtime.
- **Branches (Q33, Q34):** web repo work went on `spring2027-revisions` until the release merge (D11, done early on 2026-12-26); since then it goes directly on `main`, which Netlify deploys. Tex repo work goes on `main`, locally and on Overleaf (Overleaf syncs only with `main`): pull before, push after, and never edit the same file in both places on the same day. Both repos are tagged `fall2026-final`.
- **Planning tools** (run from the tex repo root): `python3 _revisions_spring2027/status.py ready|show ID|files TEXT|done ID "note"|validate`. Run `bash _revisions_spring2027/scan_stale.sh` for leftover Fall/three-exam/extra-credit strings. Commit messages start with the task ID.
- **Files whose names start with `_` are ignored by Quarto** (this file is one).

## 7. Open items (2026-12-21)

- Final exam date, time and room not posted.
- Course evaluations not yet released (F07, with exam item analysis and the AI-tools policy for labs and homework).
- Scope freeze Fri Jan 22 (F08).
