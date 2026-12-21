# MATH 341 revision planning: Spring 2027

This folder is the single place where the Spring 2027 revisions of MATH 341 are planned, ordered, tracked and logged.
**Nothing here changes course materials.** It only describes what will change, when, in what order, and how we will know it is done.

The folder starts with `_`, so Quarto ignores it when rendering the website. It lives in the website repo
(`math_341_diffeq`); the LaTeX repo (`math_341_diffeq_tex`) holds a one-line pointer to it.

## Files

| File | What it is | When you touch it |
|---|---|---|
| `PLAN.md` | Master plan: scope, phases, timeline, dependency graph, file-touch matrix, release schedule, risks | Rarely; when the strategy changes |
| `SPECS.md` | One spec per revision (R01-R11) plus derived work (D01-D12): goal, current files, steps, new files, acceptance checks | Before starting a revision; refine as you learn |
| `tracker.csv` | One row per task: status, dependencies, repo, files to modify/create, target date, effort, verification | Constantly (or use `status.py`) |
| `DECISIONS.md` | Open questions that block work, with options and a recommendation; decision log once settled | Resolve these first (they gate Phase 1) |
| `BACKLOG.md` | Parking lot for new ideas, plus Fall 2026 observations to feed the redesign | Any time an idea or problem occurs to you, including during Fall |
| `CHANGELOG.md` | What was actually changed, when, in which commit | After finishing each task |
| `RETRO_FALL2026.md` | Fall 2026 retrospective (F03): changes by unit, exam score summary (class-level only) | When F07 adds evaluation and item-analysis results |
| `AUDIT_LAPLACE.md` | Laplace materials audit (R06.1): defects by skill, convolution touch list, input for R06.2 | Before R06.2 and the Notes 6-8 rewrite |
| `HANDOFF.md` | Full-context hand-off for starting a new chat (read first) | Update before moving to a new chat or machine |
| `FILE_INVENTORY.md` | Generated list of files to modify, files to create, and files touched by several tasks (`status.py inventory`) | Regenerate after editing the tracker |
| `status.py` | Reads `tracker.csv`: what is ready, blocked, due soon, or touches a given file | Start of every work session |
| `scan_stale.sh` | Finds leftover Fall 2026 / three-exam / extra-credit strings in both repos | Before every release, and after each large edit |

## Workflow in one paragraph

Capture ideas in `BACKLOG.md`. Settle the blocking questions in `DECISIONS.md`. Promote a backlog item to a spec in `SPECS.md`
and a row in `tracker.csv`. Work from `python3 _revisions_spring2027/status.py ready`, which lists tasks whose dependencies are done.
Do the work on the `spring2027-revisions` branch of the web repo and on `main` of the tex repo (see PLAN.md section 8, DECISIONS Q33). When a task meets its acceptance checks, run
`python3 _revisions_spring2027/status.py done <ID> "short note"`, which marks it done and appends to `CHANGELOG.md`; then commit.

## Status vocabulary

Stored in `tracker.csv`: `todo`, `doing`, `review` (done, needs your check), `done`, `deferred` (consciously postponed, say why), `dropped`. `idea` lives only in BACKLOG.
`status.py` reports a `todo` task as `ready` or `blocked` automatically from its dependencies; you only set `doing`, `review`, `done`, `deferred`, `dropped`.

## Commands

```bash
cd ~/Documents/GitHub/math_341_diffeq
python3 _revisions_spring2027/status.py summary          # counts by phase and status
python3 _revisions_spring2027/status.py ready            # what can be worked on now
python3 _revisions_spring2027/status.py due 21           # tasks with target date in the next 21 days (or overdue)
python3 _revisions_spring2027/status.py blocked          # what is waiting and on what
python3 _revisions_spring2027/status.py show R07.2       # full detail for one task
python3 _revisions_spring2027/status.py files notes_14   # every task that touches a file matching "notes_14"
python3 _revisions_spring2027/status.py set R07.2 doing
python3 _revisions_spring2027/status.py done R07.2 "split notes_14 into 14a/14b"
python3 _revisions_spring2027/status.py inventory        # regenerate FILE_INVENTORY.md
python3 _revisions_spring2027/status.py validate         # checks for typos in dependencies, cycles, missing dates
bash _revisions_spring2027/scan_stale.sh                 # stale-string scan across both repos
```

## Starting a work session with Claude

Paste this at the start of a session so nothing has to be re-explained:

> Read `_revisions_spring2027/README.md`, `PLAN.md`, and the spec for task `<ID>` in `SPECS.md`, then run `status.py show <ID>`.
> Work only on that task, on the `spring2027-revisions` branch (web repo) or `main` (tex repo, pull first). Follow the conventions in `_COURSE-NOTES.md`.
> When finished, check each acceptance item in the spec, run `scan_stale.sh`, and update the tracker and changelog.

(`_COURSE-NOTES.md` for MATH 341 does not exist yet; creating it is task F02. The MATH 114 version is a good model.)

## Rules that keep the revision sound

1. **Decide before you edit.** If a spec has an unresolved item in DECISIONS.md, the task is blocked, whatever the calendar says.
2. **Touch each file once.** Revisions overlap on the same files (for example `notes_06.qmd` is touched by R06 and R09). The tracker's `files_modify` column and `status.py files` expose this so edits can be batched.
3. **Content before calendar before syllabus.** The syllabus quotes dates and weights that come from decisions and the calendar; write it last within its phase.
4. **Verify answers by computation**, as in MATH 114 (sympy check of every printed answer; independent cross-check of keys).
5. **Public repo, private keys.** The website repo is public (the Colab links point at it). Answer-key notebooks and exam solutions must not be committed there.
6. **Log what you did.** One line in CHANGELOG.md per finished task, with the commit hash.
