#!/usr/bin/env python3
"""Generate videos.qmd from tools/videos_inventory.csv (R15.2).

Run from the repo root:  python3 tools/make_videos_page.py [--check]
--check  regenerate in memory and report drift and problems without writing.
Edit the inventory (titles, notes, key moments), not videos.qmd.
"""
import csv, sys, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INV = ROOT / "tools" / "videos_inventory.csv"
OUT = ROOT / "videos.qmd"
TOP = "p_di4Zn4wz4"   # embedded at the top of the page

UNITS = {
    "1": "Unit 1: First-order equations (Exam 1)",
    "2": "Unit 2: Bifurcation, existence, second-order equations (Exam 2)",
    "3": "Unit 3: Laplace transforms and 2x2 linear algebra (Exam 3)",
    "4": "Unit 4: Linear and nonlinear systems (Exam 4)",
}
SKILLS = {
    "S1.1": "Classifying equations; first-order models",
    "S1.2": "Slope fields",
    "S1.3": "Separable and linear equations",
    "S1.4": "Numerical methods (Euler, RK4)",
    "S1.5": "Autonomous equations and phase lines",
    "S2.1": "Bifurcations",
    "S2.2": "Existence and uniqueness",
    "S2.3": "Second-order models",
    "S2.4": "Constant-coefficient equations",
    "S2.5": "Nonhomogeneous equations",
    "S3.1": "Laplace transforms and their properties",
    "S3.2": "Inverse transforms",
    "S3.3": "Solving IVPs with Laplace transforms",
    "S3.4": "Impulses and transfer functions",
    "S3.5": "Systems in matrix form; 2x2 matrices",
    "S3.6": "Eigenvalues and eigenvectors",
    "S4.1": "Solving x' = Ax",
    "S4.2": "Phase portraits of linear systems",
    "S4.3": "Nonlinear systems and linearization",
    "S4.4": "Nonlinear models",
    "S4.5": "Numerical methods for systems",
}
# Per-skill pointer: what to use instead when a skill has no video, or a note added after its videos.
NO_VIDEO = {
    "S1.1": "The 3Blue1Brown video above (Where to start) is the overview; for setting up models with units, use the notes.",
    "S1.4": "[Notes 2.5](notes_02_r01.qmd) has the course's version; [Lab 2](labs.qmd) runs these methods in Python.",
    "S2.3": "No video yet for the Newton's-law recipe and nondimensionalization. Use [Notes 3.6](notes_03_r02.qmd); the RLC video above is the same equation in a circuit.",
    "S4.5": "No video yet. Use [Notes 12.5](notes_12_r01.qmd) and [Lab 5](labs.qmd); practiced in Lab 5, not on the exams.",
}
TOPIC_PAGES = {  # where additional-topic videos now live
    "IW4Reburjpc": "topics_06_r01.qmd", "AgKQQtEc9dk": "topics_06_r01.qmd",
    "-0PcTH-ESBE": "topics_11_r01.qmd",
}
PAGE_TITLES = {
    "topics_06_r01.qmd": "Convolution", "topics_11_r01.qmd": "Nonhomogeneous systems",
    "topics_07.qmd": "Power series solutions", "topics_09.qmd": "Bessel functions",
    "topics_12.qmd": "The Hodgkin-Huxley equations",
}

def url(vid, t=None):
    return f"https://www.youtube.com/watch?v={vid}" + (f"&t={t}s" if t is not None else "")

def link(r):
    return f"[{r['title']}]({url(r['video_id'])}) ({r['channel']}, {r['length']})"

def cell(s):
    return s.replace("|", "\\|")

def build(rows):
    out = []
    top = next(r for r in rows if r["video_id"] == TOP)
    out += ['---', 'title: "Supplementary Videos"', 'subtitle: "Free videos to go with the notes, by unit and skill"', '---', '',
            "These are free, third-party videos to use alongside class, the notes and the homework. They are **not** a substitute "
            "for coming to class, and your instructor did not make them, so notation and the order of topics differ from ours. Many "
            "videos write $y(x)$ where the course writes $x(t)$. If a video and the notes ever seem to disagree, follow the notes and "
            "ask in class or office hours.", '',
            "Videos are listed by the skills for each unit (the skill list is in the [syllabus](index.qmd)), so you can find one for "
            "the skill you are working on. The Notes column says when a video goes beyond the course or uses different names.", '',
            "## Where to start", '',
            "If you watch only one video, start with this one: a visual tour of what differential equations are about, before the details.", '',
            '<div class="ratio ratio-16x9" style="max-width: 720px;">',
            f'<iframe src="https://www.youtube-nocookie.com/embed/{TOP}" title="{top["channel"]}: {top["title"]}" loading="lazy" '
            'allow="accelerometer; encrypted-media; picture-in-picture" allowfullscreen></iframe>', '</div>', '',
            f'*{top["channel"]}, "{top["title"]}" ({top["length"]}).*', '']
    for u, name in UNITS.items():
        out += [f"## {name}", "", "| Skill | Topic | Videos | Notes |", "|---|---|---|---|"]
        for s in [k for k in SKILLS if k.startswith(f"S{u}.")]:
            vids = [r for r in rows if r["skill"] == s and r["role"] in ("core", "application", "refresher") and r["video_id"] != TOP]
            if not vids:
                out.append(f"| {s} | {SKILLS[s]} | {NO_VIDEO.get(s, 'No video yet; use the notes.')} | |")
                continue
            vtxt = "<br>".join(cell(link(r)) + (" *(application)*" if r["role"] == "application" else "") for r in vids)
            ntxt = "<br>".join(cell(r["notation_or_skip"]) for r in vids if r["notation_or_skip"])
            extra = NO_VIDEO.get(s)
            if extra:
                ntxt = (ntxt + "<br>" if ntxt else "") + extra
            out.append(f"| {s} | {SKILLS[s]} | {vtxt} | {ntxt} |")
        out.append("")
    add = [r for r in rows if r["role"] == "additional"]
    out += ["## Additional topics", "",
            "These go with the [additional topics](topics.qmd) pages, which are not on the exams.", "",
            "| Topic page | Videos |", "|---|---|"]
    pages = {}
    for r in add:
        pages.setdefault(TOPIC_PAGES.get(r["video_id"], r["found_in"]), []).append(r)
    for pg, rs in pages.items():
        out.append(f"| [{PAGE_TITLES.get(pg, pg)}]({pg}) | " + "<br>".join(cell(link(r)) for r in rs) + " |")
    out += ["", "## Calculus refresher", "",
            "For integration techniques, partial fractions and other calculus you need here, see the videos on [Calculus Review](calc_review.qmd).", ""]
    km = [r for r in rows if r["key_moments"].strip()]
    if km:
        out += ["## Key moments in the longer videos", "",
                "Times are approximate, so you may need to back up a few seconds.", ""]
        for r in km:
            out.append(f"**[{r['title']}]({url(r['video_id'])}) ({r['length']})**\n")
            for item in r["key_moments"].split(";"):
                m = re.match(r"\s*(\d+):(\d{2})(?::(\d{2}))?\s+(.*)", item)
                if not m:
                    continue
                a, b, c, txt = m.groups()
                secs = int(a) * 3600 + int(b) * 60 + int(c) if c else int(a) * 60 + int(b)
                stamp = f"{a}:{b}:{c}" if c else f"{a}:{b}"
                out.append(f"- [{stamp}]({url(r['video_id'], secs)}) {txt}")
            out.append("")
    out += ["## Using videos well", "",
            "- **Pause and try it.** When a video starts an example, pause, work it on paper, then compare.",
            "- **Match the video to a gap.** Use a video when something from class did not click, not instead of the notes and homework.",
            "- **Translate the notation.** Rewrite the video's $y(x)$ as $x(t)$ and keep units in mind; the exams use the course's notation and names.",
            "- **Skip what we do not cover.** The Notes column flags parts that go beyond the course (for example, matrices larger than 2x2).", ""]
    return "\n".join(out)

def problems(rows):
    p = []
    for r in rows:
        if r["role"] in ("core", "application", "refresher", "additional") and not (r["title"] and r["channel"] and r["length"]):
            p.append(f"{r['video_id']}: missing title, channel or length")
    covered = {r["skill"] for r in rows if r["role"] in ("core", "application", "refresher")}
    for s in SKILLS:
        if s not in covered and s not in NO_VIDEO:
            p.append(f"{s}: no video and no NO_VIDEO entry")
    return p

def main():
    rows = list(csv.DictReader(open(INV, newline="")))
    text = build(rows)
    probs = problems(rows)
    for x in probs:
        print("PROBLEM:", x)
    if "--check" in sys.argv:
        cur = OUT.read_text() if OUT.exists() else ""
        print("videos.qmd is up to date" if cur == text else "videos.qmd differs from the inventory: regenerate")
        sys.exit(1 if probs or cur != text else 0)
    OUT.write_text(text)
    print(f"wrote {OUT.name}: {sum(1 for r in rows if r['role'] != 'unavailable')} videos")

if __name__ == "__main__":
    main()
