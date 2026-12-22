# Videos page design (R15.1)

Written 2026-12-22. Planning only: no public page changes yet. Data: `videos_inventory.csv` (one row per video).

## Inventory

- The notes and additional-topics pages embed **52 distinct videos** (YouTube iframes): 41 in `notes_01`-`notes_13`
  (`notes_14` and the new Notes 2.5, 3.5 and 3.6 have none), 10 on `topics_04/06/07/08/09/10/12`, and one
  (partial fractions) is also on `calc_review.qmd`. `calc_review.qmd` keeps its own six calculus-refresher videos;
  the videos page links to that page rather than repeating them.
- The inventory records, for each video: where it is now, its topic (from the heading above the embed), the unit
  and skill it serves, and its role: `core` (teaches the skill), `application` (a model in context), `refresher`,
  or `additional` (topics not examined in Spring 2027: convolution, variation of parameters for systems, series,
  Bessel, Hodgkin-Huxley).
- **Still blank:** title, channel, length, notation notes and key moments. YouTube is not reachable from the
  build environment, so these are filled in R15.2, either by allowing youtube.com for the session (also needed to
  verify key-moment timestamps in R15.3-R15.6) or by the instructor pasting titles and lengths.

## Coverage by skill

| Skill | Videos | Gap |
|---|---|---|
| S1.1 | 1 (3Blue1Brown overview) | models with units: none specific |
| S1.2 | 1 | |
| S1.3 | 3 | |
| **S1.4** | **0** | **Euler, error and order, RK4: find (R15.3)** |
| S1.5 | 2 | |
| S2.1 | 1 | |
| S2.2 | 2 (both now on additional-topics pages) | |
| **S2.3** | 1 (RLC, application) | **Newton's law recipe and nondimensionalization: find** |
| S2.4 | 2 | |
| S2.5 | 4 | **resonance: find** |
| S3.1 | 3 | **Heaviside functions, shift and switching properties: find (R15.5, after R06)** |
| S3.2 | 1 (partial fractions, from Calculus Review) | completing the square for inverse transforms |
| S3.3 | 2 | |
| S3.4 | 2 | **transfer function and impulse response: find** |
| S3.5 | 4 | flag parts beyond 2x2 (R08.1) |
| S3.6 | 1 | |
| S4.1 | 3 | |
| S4.2 | 3 | |
| S4.3 | 3 | |
| S4.4 | 4 | |
| **S4.5** | **0** | **solve_ivp and stiffness: find (or 'none' with a pointer to Lab 5)** |

Additional topics: 9 videos (convolution 2, systems variation of parameters 1, series 3, Bessel 2, Hodgkin-Huxley 1).

## Page design (`videos.qmd`, built in R15.2)

Follows MATH 114's page (Q28):

1. **Intro:** free, third-party and supplementary; lecture takes precedence; notation and order differ (the course
   writes x(t); most videos write y(x)); timestamps are approximate.
2. **Where to start:** the 3Blue1Brown overview, embedded (the only embed on the page).
3. **One section per unit** (Units 1-4, matching the four exams), each a table:
   `Skill | Topic | Video (title, channel) | Length | Notes`. Rows ordered by skill; a skill with no video gets a row
   saying so and pointing to the notes or lab. The Notes column flags notation differences and parts to skip.
4. **Applications:** model videos (circuits, Torricelli, predator-prey, SIR, pendulum) can sit in their skill's
   table or in a short "Models in context" list per unit; one table per unit keeps the page scannable.
5. **Additional topics:** one table for the nine videos on topics outside the exams.
6. **Calculus refresher:** one line linking to Calculus Review.
7. **Key moments:** timestamped lists for the long videos, added unit by unit before each exam kit (R15.3-R15.6),
   labeled approximate.

Navigation: add **Videos** to the Resources menu (the top navbar already has eight entries). Link it from each
notes page with a one-line pointer ("Another explanation: see Videos, Unit 2, S2.4") replacing the video section
(R15.7, done as each notes file is revised; a final sweep catches the rest).

## Generation and checks

- R15.2 generates `videos.qmd` from `videos_inventory.csv` (small script, so the page and the inventory cannot
  drift) and adds the R15.8 check: every link resolves, every exam skill has a row, no notes page embeds an iframe
  except Notes 1.
- The pointer lines and the removal of embeds from notes pages happen file by file (R15.7); notes not yet revised
  keep their embeds until then, so nothing is lost in between.

## Decisions for the instructor

Decided 2026-12-22: (1) keep the Notes 1 embed, also at the top of the page; (2) Resources menu; (3) still open (see below).


1. Keep the 3Blue1Brown video embedded in Notes 1 (Q28 candidate)? Recommended: yes, and also embed it at the top
   of the videos page.
2. Videos under Resources (recommended) or as a top-level navbar entry?
3. Titles and lengths: allow youtube.com for the session (also enables timestamp checks later), or paste them?
