#!/usr/bin/env python3
"""Build the Key Examples pages from key_examples.yml (R14.2; design in math_341_diffeq_tex/_revisions_spring2027/KEY_EXAMPLES_DESIGN.md).

Usage (from the web repo root):
    python3 tools/build_key_examples.py            # check the data, write the pages and the LaTeX files
    python3 tools/build_key_examples.py --check    # check only, write nothing
    python3 tools/build_key_examples.py --pdf      # also build the PDFs with LuaLaTeX and copy them to downloads/
    python3 tools/build_key_examples.py --strict   # also fail when a unit does not yet cover all of its skills

Writes:
    key_examples.qmd                  index (lists the units whose entries are complete)
    key_examples_0N.qmd               one page per unit in the data file; a unit that does not yet cover
                                      every skill is written with `draft: true`, so Quarto leaves it out
    <tex repo>/Handouts/KeyExamples/MATH341_KeyExamples_Unit0N.tex   printable version (grayscale)
Checks (errors make the exit status 1):
    - skill ids exist in SKILLS.md and belong to their unit; each listed skill has at least one example
    - every link points to an existing file and an explicit {#id} anchor in it
    - no link goes to a review page, a homework solution page, a lab, or the tex repo
    - each example's answer matches a \\boxed{...} result in the linked section (when the section has one;
      set `check_answer: false` on an example to skip it)
    - no statement or answer repeats private material: 12 words in a row, or a formula of 10+ characters, found
      in the Spring exams and keys or the homework answer keys (R14.8)
Coverage (a skill of the unit with no entry) is reported for every unit, and is an error only with --strict.
"""
import os, re, sys, shutil, subprocess
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # repo root (this file is in tools/)
TEXREPO = os.environ.get("MATH341_TEX_REPO", os.path.join(os.path.dirname(ROOT), "math_341_diffeq_tex"))
DATA = os.environ.get("MATH341_KEY_DATA", os.path.join(ROOT, "key_examples.yml"))
# the skill list lives in the private tex repo, a sibling folder of this repo
SKILLS = os.path.join(TEXREPO, "_revisions_spring2027", "SKILLS.md")
SITE = "https://math341diffeq.netlify.app"
FORBIDDEN = re.compile(r"^(review_\d|reviews\.qmd|solutions_\d|select_hw_solutions|notebooks/|labs\.qmd|downloads/)")
args = set(sys.argv[1:])
CHECK_ONLY, STRICT, PDF = "--check" in args, "--strict" in args, "--pdf" in args

errors, notes = [], []
def err(msg): errors.append(msg)
def note(msg): notes.append(msg)

# ---------------------------------------------------------------- inputs
if os.path.exists(SKILLS):
    _rows = re.findall(r"^\|\s*(S\d\.\d)\s*\|\s*(.+?)\s*\|[^|]*\|([^|]*)\|", open(SKILLS, encoding="utf-8").read(), re.M)
    skills = {sid: text for sid, text, _ in _rows}
    # skills assessed on no exam (the "Assessed in" column has no "Exam"), such as S4.5 (lab only), get no Key Examples entry
    exam_skills = {sid for sid, _, where in _rows if "Exam" in where}
else:  # tex repo not checked out beside this one: build anyway, without the skill-list checks
    print("note: " + SKILLS + " not found; skipping the skill-id checks")
    skills = None; exam_skills = set()
data = yaml.safe_load(open(DATA, encoding="utf-8"))
units = data.get("units") or []

# ---------------------------------------------------------------- link and answer checks
_files = {}
def source(path):
    if path not in _files:
        full = os.path.join(ROOT, path)
        _files[path] = open(full, encoding="utf-8").read() if os.path.exists(full) else None
    return _files[path]

def section(text, anchor):
    """Text of the heading or div that carries {#anchor ...}, up to the next heading of the same level or
    the div's closing fence. None if there is no explicit anchor."""
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if re.search(r"\{#" + re.escape(anchor) + r"[\s}]", line):
            m = re.match(r"^(#+)\s", line)
            if m:
                lev = len(m.group(1))
                j = next((k for k in range(i + 1, len(lines)) if re.match(r"^#{1,%d}\s" % lev, lines[k])), len(lines))
                return "\n".join(lines[i:j])
            f = re.match(r"^(:{3,})", line)
            if f:
                j = next((k for k in range(i + 1, len(lines)) if lines[k].strip() == f.group(1)), len(lines))
                return "\n".join(lines[i:j])
            return line
    return None

def boxed(text):
    out, i = [], 0
    while True:
        i = text.find(r"\boxed{", i)
        if i < 0:
            return out
        j, depth = i + len(r"\boxed{"), 1
        while j < len(text) and depth:
            depth += {"{": 1, "}": -1}.get(text[j], 0); j += 1
        out.append(text[i + len(r"\boxed{"):j - 1]); i = j

def canon(s):
    s = s.replace("$", "").replace(r"\left", "").replace(r"\right", "").replace(r"\dfrac", r"\frac")
    s = re.sub(r"\\[,;:! ]|\\quad|\\qquad|\\text\{[^}]*\}|\\mathrm\{([^}]*)\}", lambda m: m.group(1) or "", s)
    return re.sub(r"[\s.,;]", "", s)

def check_example(uid, sid, k, ex):
    where = f"{sid} example {k + 1}"
    for field in ("level", "link", "label", "statement", "answer"):
        if not ex.get(field):
            err(f"{where}: missing '{field}'")
    if ex.get("level") not in ("A", "B"):
        err(f"{where}: level must be A or B")
    link = ex.get("link", "")
    if "#" not in link:
        err(f"{where}: link '{link}' needs an anchor (file.qmd#id)"); return
    path, anchor = link.split("#", 1)
    if FORBIDDEN.match(path) or link.startswith(("http", "..")):
        err(f"{where}: link '{link}' goes to a page key examples must not use (reviews, homework solutions, labs, other sites)"); return
    text = source(path)
    if text is None:
        err(f"{where}: link '{link}': file {path} does not exist"); return
    sec = section(text, anchor)
    if sec is None:
        err(f"{where}: link '{link}': no explicit {{#{anchor}}} anchor in {path}"); return
    if ex.get("check_answer", True) is False:
        return
    results = boxed(sec)
    if not results:
        note(f"{where}: {link} has no \\boxed result to compare with the answer (check it by hand)")
    elif not any(canon(b) and (canon(b) in canon(ex.get("answer", "")) or canon(ex.get("answer", "")) in canon(b)) for b in results):
        err(f"{where}: answer '{ex.get('answer')}' matches none of the boxed results in {link}: " + "; ".join(results[:3]))

complete = {}
for u in units:
    uid = int(u["unit"])
    unit_skills = sorted(s for s in skills if s.startswith(f"S{uid}.") and s in exam_skills) if skills is not None else []
    seen = set()
    for s in u.get("skills") or []:
        sid = s.get("id")
        if skills is not None and sid not in skills:
            err(f"unit {uid}: unknown skill id {sid} (not in SKILLS.md)"); continue
        if not sid.startswith(f"S{uid}."):
            err(f"unit {uid}: skill {sid} belongs to another unit")
        if sid in seen:
            err(f"unit {uid}: skill {sid} listed twice")
        seen.add(sid)
        for field in ("title", "result"):
            if not s.get(field):
                err(f"{sid}: missing '{field}'")
        exs = s.get("examples") or []
        if not exs:
            err(f"{sid}: no examples")
        for k, ex in enumerate(exs):
            check_example(uid, sid, k, ex)
    missing = [s for s in unit_skills if s not in seen]
    complete[uid] = not missing
    if not seen:
        note(f"unit {uid}: no entries yet (no page written)")
    elif missing:
        (err if STRICT else note)(f"unit {uid}: no entry yet for {', '.join(missing)}" + ("" if STRICT else " (page written as a draft)"))

# ---------------------------------------------------------------- answer-key leakage (R14.8)
# Key Examples are public. Nothing in a statement or answer may come from private material: the exams and
# their keys (Exams/Spring2027) or the homework answer keys (Homework/Spring2027/*_AnswerKey.md). Two tests:
# a run of 12 words in a row, or a formula of 10+ characters (not counting command names), that also
# appears in a private file. Study guides and formula sheets are posted for students, so they are not private.
def _plain(t):
    t = re.sub(r"%.*", " ", t)                                  # LaTeX comments
    t = re.sub(r"\\(textbf|emph|textit|mathrm|text|operatorname)\{([^{}]*)\}", r"\2", t)
    t = re.sub(r"[*_`]", "", t)
    return re.sub(r"\s+", " ", t.lower())
def _formulas(t):
    out = set()
    for m in re.findall(r"\$([^$]+)\$|\\\[(.+?)\\\]", t, re.S):
        f_ = re.sub(r"\s+|\\[,;!]|\\(left|right|big|bigl|bigr|dfrac|tfrac)", "", (m[0] or m[1])).replace("dfrac", "frac")
        if len(re.sub(r"\\[A-Za-z]+|[{}]", "", f_)) >= 10:   # ignore command names and braces: \omega_0=3, \mathbf{v}=(1,-1) are too generic
            out.add(f_)
    return out
private = []
for pat in ("Exams/Spring2027/*/*.tex", "Homework/Spring2027/*_AnswerKey.md"):
    import glob as _g
    for p in _g.glob(os.path.join(TEXREPO, pat)):
        if re.search(r"_(StudyGuide|FormulaSheet)\.tex$", p):   # posted for students: public
            continue
        private.append((os.path.relpath(p, TEXREPO), open(p, encoding="utf-8", errors="ignore").read()))
if not private:
    note("private exam and answer-key files not found: leakage check skipped")
priv_text = {p: _plain(t) for p, t in private}
def _squash(t):  # whole file with spaces and spacing commands removed: formulas are looked up as substrings
    return re.sub(r"\s+|\\[,;!]|\\(left|right|big|bigl|bigr)", "", t).replace("dfrac", "frac").replace("tfrac", "frac")
priv_flat = {p: _squash(t) for p, t in private}
for u in units:
    for sk in u.get("skills") or []:
        for k, ex in enumerate(sk.get("examples") or []):
            txt = (ex.get("statement") or "") + " " + (ex.get("answer") or "")
            words = re.findall(r"[a-z0-9]+", _plain(re.sub(r"\$[^$]*\$", " ", txt)))
            runs = {" ".join(words[i:i + 12]) for i in range(len(words) - 11)}
            for p in priv_text:
                plain_words = " ".join(re.findall(r"[a-z0-9]+", re.sub(r"\$[^$]*\$", " ", priv_text[p])))
                hit = next((r for r in runs if r in plain_words), None)
                same = {f_ for f_ in _formulas(txt) if f_.replace("tfrac", "frac") in priv_flat[p]}
                if hit or same:
                    err(f"{sk['id']} example {k + 1}: matches private file {p}: " + (f'"{hit}"' if hit else "formula " + sorted(same)[0]))

# ---------------------------------------------------------------- writers
def md_paragraphs(s):
    return "\n\n".join(l.strip() for l in str(s).strip().splitlines() if l.strip())

def unit_page(u):
    uid = int(u["unit"])
    out = ["---", f'title: "Key Examples: Unit {uid}"', f'subtitle: "{u["title"]} ({u["exam"]})"', "toc: true", "toc-depth: 2"]
    if not complete[uid]:
        out.append("draft: true")
    out += ["---", "", "<!-- Generated by tools/build_key_examples.py from key_examples.yml: edit the data file, not this page. -->", ""]
    out.append(f"This page restates the main results of each Unit {uid} skill and points to two worked examples: **Example A** is straightforward, and **Example B** is more involved. Each example shows its statement and final answer; try it on paper first, then open the full solution if you need it. These examples come from the course notes and examples pages: they are not homework, review or exam problems.")
    pdf = f"downloads/MATH341_KeyExamples_Unit{uid:02d}.pdf"
    if os.path.exists(os.path.join(ROOT, pdf)):
        out.append(f"\n[Printable PDF of this page]({pdf})")
    for s in u["skills"]:
        out += ["", f"## {s['id']} {s['title']} {{#{s['id'].lower().replace('.', '-')}}}", ""]
        src = [s["textbook"]] if s.get("textbook") else []
        src += [f"[{notes_label(n)}]({n})" for n in s.get("notes") or []]
        if src:
            out += [" · ".join(src), ""]
        out += ["::: {.rule-box}", md_paragraphs(s["result"]), ":::", ""]
        for ex in s.get("examples") or []:
            lvl = "straightforward" if ex["level"] == "A" else "more involved"
            out += ["::: {.key-example}", f"**Example {ex['level']} ({lvl}).** {ex['statement']}", "",
                    f"**Answer:** {ex['answer']} · [Full solution: {ex['label']}]({ex['link']})", ":::", ""]
        if s.get("watch_for"):
            out += [f"*Watch for:* {s['watch_for']}", ""]
    return "\n".join(out).rstrip() + "\n"

def notes_label(path):
    m = re.match(r"notes_(\d+)(?:_r0(\d))?\.qmd", path)
    if not m:
        return os.path.splitext(path)[0]
    n, r = int(m.group(1)), m.group(2)
    return f"Notes {n}" + (f".{int(r) + 4}" if r else "")

def index_page():
    out = ["---", 'title: "Key Examples"', 'subtitle: "The main result of every exam skill, with two worked examples each"']
    if not any(complete.values()):
        out.append("draft: true   # until the first unit is complete")
    out += ["---", "",
           "<!-- Generated by tools/build_key_examples.py from key_examples.yml: edit the data file, not this page. -->", "",
           "Each Key Examples page covers one exam unit. For every skill on that exam it restates the main result and points to two worked examples from the notes and examples pages: **Example A** is straightforward and **Example B** is more involved. Each example shows its statement and final answer, so you can use the page as a self-test, and links to the full solution.", ""]
    for u in units:
        uid = int(u["unit"])
        if complete[uid]:
            out.append(f"- [Unit {uid}: {u['title']}](key_examples_{uid:02d}.qmd) ({u['exam']})")
        else:
            out.append(f"- Unit {uid}: {u['title']} ({u['exam']}): posted before the exam")
    return "\n".join(out) + "\n"

LATEX_SPECIAL = {"&": r"\&", "%": r"\%", "#": r"\#", "_": r"\_", "~": r"\textasciitilde{}", "^": r"\textasciicircum{}"}
def md2tex(s):
    """Small Markdown-to-LaTeX for the data fields: math kept, **bold**, *italic*, `code`, [text](link) -> text."""
    parts = re.split(r"(\$\$.+?\$\$|\$[^$]+\$)", str(s), flags=re.S)
    out = []
    for p in parts:
        if p.startswith("$"):
            out.append(p.replace("$$", "$$") if not p.startswith("$$") else r"\[" + p[2:-2] + r"\]"); continue
        p = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", p)
        p = "".join(LATEX_SPECIAL.get(c, c) for c in p)
        p = re.sub(r"`([^`]+)`", r"\\texttt{\1}", p)
        p = re.sub(r"\*\*(.+?)\*\*", r"\\textbf{\1}", p)
        p = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"\\emph{\1}", p)
        p = p.replace("“", "``").replace("”", "''")
        out.append(p)
    return "".join(out)

def unit_tex(u):
    uid = int(u["unit"])
    L = [r"% !TEX program = lualatex",
         f"% MATH 341 Key Examples, Unit {uid}: GENERATED by build_key_examples.py (web repo) from key_examples.yml. Do not edit.",
         r"\documentclass[11pt]{article}",
         r"\usepackage{Styles/diffeq341print} % grayscale colors, black links",
         r"\usepackage{amsmath,amssymb}", r"\usepackage[letterpaper,margin=0.75in]{geometry}",
         r"\usepackage{fontspec}", r"\IfFontExistsTF{Times New Roman}{\setmainfont{Times New Roman}}{\setmainfont{TeX Gyre Termes}}",
         r"\usepackage[most]{tcolorbox}", r"\usepackage{needspace}", r"\usepackage[colorlinks=true,allcolors=black]{hyperref}",
         r"\usepackage{xurl}",
         r"\newtcolorbox{rulebox}{colback=black!5,colframe=black!55,boxrule=0.6pt,arc=2pt,left=6pt,right=6pt,top=3pt,bottom=3pt}",
         r"\setlength{\parindent}{0pt}\setlength{\parskip}{0.45em}\pagestyle{plain}",
         r"\begin{document}",
         r"\begin{center}{\Large\bfseries MATH 341 Differential Equations \textperiodcentered{} Key Examples}\\[0.2em]",
         f"{{\\large Unit {uid}: {md2tex(u['title'])} ({md2tex(u['exam'])})}}\\\\[0.2em]",
         f"{{\\small Spring 2027 \\textperiodcentered{{}} Full solutions on the course website: \\url{{{SITE}/key_examples_{uid:02d}.html}}}}\\end{{center}}",
         r"Each skill below restates the main result and gives two examples, with their final answers: \textbf{Example A} is straightforward and \textbf{Example B} is more involved. Try each one on paper before checking the answer; the full solution is at the address given."]
    for s in u["skills"]:
        L += ["", r"\needspace{8\baselineskip}", f"\\subsection*{{{s['id']} \\ {md2tex(s['title'])}}}"]
        src = [md2tex(s["textbook"])] if s.get("textbook") else []
        src += [notes_label(n) for n in s.get("notes") or []]
        if src:
            L.append(r"{\small " + r" \textperiodcentered{} ".join(src) + "}")
        L += [r"\begin{rulebox}", "\n\n".join(md2tex(l.strip()) for l in str(s["result"]).strip().splitlines() if l.strip()), r"\end{rulebox}"]
        for ex in s.get("examples") or []:
            lvl = "straightforward" if ex["level"] == "A" else "more involved"
            path, anchor = ex["link"].split("#", 1)
            url = f"{SITE}/{os.path.splitext(path)[0]}.html\\#{anchor}"
            L += ["", f"\\textbf{{Example {ex['level']} ({lvl}).}} {md2tex(ex['statement'])}", "",
                  f"\\textbf{{Answer:}} {md2tex(ex['answer'])}\\\\",
                  f"{{\\small Full solution: {md2tex(ex['label'])} \\textperiodcentered{{}} {{\\footnotesize\\url{{{url}}}}}}}"]
        if s.get("watch_for"):
            L += ["", f"\\emph{{Watch for:}} {md2tex(s['watch_for'])}"]
    L.append(r"\end{document}")
    return "\n".join(L) + "\n"

# ---------------------------------------------------------------- write
if not CHECK_ONLY and not errors:
    texdir = os.path.join(TEXREPO, "Handouts", "KeyExamples")
    have_tex = os.path.isdir(TEXREPO)
    if have_tex:
        os.makedirs(texdir, exist_ok=True)
    else:
        note(f"tex repo not found at {TEXREPO}: LaTeX files not written (set MATH341_TEX_REPO)")
    for u in units:
        uid = int(u["unit"])
        if not u.get("skills"):
            continue
        open(os.path.join(ROOT, f"key_examples_{uid:02d}.qmd"), "w", encoding="utf-8").write(unit_page(u))
        if have_tex:
            name = f"MATH341_KeyExamples_Unit{uid:02d}"
            open(os.path.join(texdir, name + ".tex"), "w", encoding="utf-8").write(unit_tex(u))
            if PDF:
                eng = shutil.which("lualatex")
                if not eng:
                    note("lualatex not found: PDFs not built"); continue
                build = os.path.join(os.path.expanduser("~"), "build", "math341_key_examples"); os.makedirs(build, exist_ok=True)
                env = dict(os.environ, TEXINPUTS=TEXREPO + os.sep + os.pathsep)
                for _ in range(2):
                    r = subprocess.run([eng, "-interaction=nonstopmode", "-halt-on-error", f"-output-directory={build}",
                                        os.path.join(texdir, name + ".tex")], cwd=TEXREPO, env=env, capture_output=True, text=True)
                if r.returncode:
                    err(f"unit {uid}: LaTeX failed: " + " ".join(l for l in r.stdout.splitlines() if l.startswith("!"))[:300])
                else:
                    shutil.copy(os.path.join(build, name + ".pdf"), os.path.join(ROOT, "downloads", name + ".pdf"))
                    note(f"unit {uid}: built downloads/{name}.pdf (check it in grayscale: python3 tools/check_grayscale.py downloads/{name}.pdf)")
    open(os.path.join(ROOT, "key_examples.qmd"), "w", encoding="utf-8").write(index_page())

for n in notes:
    print("note: " + n)
for e in errors:
    print("ERROR: " + e)
n_ex = sum(len(s.get("examples") or []) for u in units for s in u.get("skills") or [])
print(f"build_key_examples: {len(units)} unit(s), {sum(len(u.get('skills') or []) for u in units)} skill entries, {n_ex} examples; "
      + ("no errors" if not errors else f"{len(errors)} error(s)") + ("" if CHECK_ONLY or errors else "; pages written"))
sys.exit(1 if errors else 0)
