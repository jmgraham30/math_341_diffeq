#!/usr/bin/env python3
"""Compare the web syllabus (index.qmd) with the LaTeX syllabus (math_341_diffeq_tex/Syllabus/MATH341Spring2027.tex).

Usage:  python3 tools/check_syllabus.py [path/to/MATH341Spring2027.tex] [--show]
Both files are reduced to plain sentences per section (headings matched by name; markup, links and math
formatting stripped). Reports headings present in only one file and, per section, sentences that appear in
only one file. --show prints those sentences. Exit status 1 if anything differs. R01.2 ("diff for drift").
"""
import os, re, sys, difflib

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
args = [a for a in sys.argv[1:] if not a.startswith("--")]; show = "--show" in sys.argv
TEX = args[0] if args else os.path.join(ROOT, "..", "math_341_diffeq_tex", "Syllabus", "MATH341Spring2027.tex")
if not os.path.exists(TEX):
    sys.exit(f"check_syllabus: {TEX} not found (pass the path to the LaTeX syllabus)")

def norm(s):
    s = s.replace("\u2019", "'").replace("\u2013", "-").replace("\u2014", "-").replace("---", "-").replace("--", "-").replace("~", " ")
    s = re.sub(r"[`*$\\{}]", "", s)
    s = re.sub(r"\s+", " ", s).strip().lower()
    return s.replace("2times2", "2x2").replace("mathbfx' = amathbfx", "x' = ax")

NOISE = re.compile(r"tabcolsep|raggedright|noalign|tightlist|hfill|needspace|endhead|endlastfoot|endfirsthead|endfoot|fcolorbox|^l+@$|^real0|arraybackslash|^>|^<|>$")

def words(text):
    text = re.sub(r"\\(nolinkurl|textless|textgreater)", " ", text)
    w = [t for t in norm(text).split() if t and not NOISE.search(t)]
    return [u for u in (re.sub(r"^[(\[\"']+|[)\],;:.!?\"']+$", "", t) for t in w) if u and u != "-"]

def sentences(text):
    out = []
    for p in re.split(r"(?<=[.!?:])\s+|\n\s*\n", text):
        p = norm(p)
        if len(p) > 25: out.append(p)
    return out

def qmd_sections(path, tex_heads=()):
    t = open(path, encoding="utf-8").read()
    def callout(m):
        title = re.sub(r"\s*\(expand\)\s*$", "", m.group(1))
        return ("### " + title) if norm(title) in tex_heads else title
    t = re.sub(r'^:::+ *\{[^}]*title="([^"]*)"[^}]*\}\s*$', callout, t, flags=re.M)
    t = re.sub(r"\A---.*?\n---\n", "", t, flags=re.S)
    t = re.sub(r"```.*?```", "", t, flags=re.S)
    t = re.sub(r"<!--.*?-->", "", t, flags=re.S)
    t = re.sub(r"^:::.*$", "", t, flags=re.M)
    t = re.sub(r"!\[[^\]]*\]\([^)]*\)(\{[^}]*\})?", "", t)
    t = re.sub(r"<([^ <>]+)>", r"\1", t)
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)(\{[^}]*\})?", r"\1", t)
    t = re.sub(r"\{\{<[^>]*>\}\}", "", t)
    t = re.sub(r"\{[.#][^}]*\}", "", t)
    t = re.sub(r"^\s*[-*] ", "", t, flags=re.M)
    t = re.sub(r"^\|[-| :]+\|$", "", t, flags=re.M)
    t = t.replace("|", " ")
    return split(t, r"^#{2,4}\s+(.+?)\s*$")

def tex_sections(path):
    t = open(path, encoding="utf-8").read()
    t = t[t.find(r"\begin{document}"):].replace(r"\site", "https://math341diffeq.netlify.app")
    t = re.sub(r"(?<!\\)%.*", "", t)
    t = re.sub(r"\\(sub)*section\*?\{([^}]*)\}", lambda m: "\n@@H " + m.group(2) + "\n", t)
    t = re.sub(r"\\href\{[^}]*\}\{([^}]*)\}", r"\1", t)
    t = re.sub(r"\\url\{([^}]*)\}", r"\1", t)
    t = re.sub(r"\\includegraphics(\[[^\]]*\])?\{[^}]*\}", " ", t)
    t = re.sub(r"\\email\{([^}]*)\}", r"\1", t)
    t = re.sub(r"\\(textbf|textit|emph|texttt|mbox|text)\{", "{", t)
    t = re.sub(r"\\(begin|end)\{[^}]*\}(\[[^\]]*\])?(\{[^}]*\})*", "\n", t)
    t = re.sub(r"\\item(\[[^\]]*\])?", "\n", t)
    t = re.sub(r"\\(hline|toprule|midrule|bottomrule|noindent|smallskip|medskip|bigskip|par|newpage|clearpage|centering)\b", " ", t)
    t = re.sub(r"\\(vspace|hspace)\*?\{[^}]*\}", " ", t)
    t = t.replace("&", " ").replace(r"\\", "\n").replace(r"\%", "%").replace(r"\&", "&").replace(r"\_", "_").replace(r"\#", "#").replace(r"\$", "$")
    return split(t, r"^@@H (.+?)\s*$")

def split(t, pat):
    secs, name, buf = {}, "(top)", []
    for line in t.splitlines():
        m = re.match(pat, line)
        if m:
            secs[name] = "\n".join(buf); name, buf = norm(m.group(1)), []
        else:
            buf.append(line)
    secs[name] = "\n".join(buf)
    return secs

x = tex_sections(TEX); q = qmd_sections(os.path.join(ROOT, "index.qmd"), set(x))
# intentional differences (print version vs web page): (section, text only in the tex)
ALLOWED = {("instructor information", "the online version of")}
problems = 0
only_q = [h for h in q if h not in x and h != "(top)"]; only_x = [h for h in x if h not in q and h != "(top)"]
for h in only_q: print(f"heading only in index.qmd: {h}"); problems += 1
for h in only_x: print(f"heading only in the tex:   {h}"); problems += 1
for h in q:
    if h not in x or h == "(top)": continue
    a, b = words(q[h]), words(x[h])
    ops = [o for o in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes()
           if o[0] != "equal" and not (o[2] == o[1] and (h, " ".join(b[o[3]:o[4]])) in ALLOWED)]
    if not ops: continue
    problems += len(ops)
    print(f"[{h}] {len(ops)} difference(s)")
    if show:
        for tag, i1, i2, j1, j2 in ops:
            ctx = " ".join(a[max(0, i1 - 5):i1])
            print(f"   ...{ctx} | qmd: {' '.join(a[i1:i2])[:160]!r} | tex: {' '.join(b[j1:j2])[:160]!r}")
print("check_syllabus: no drift" if not problems else f"check_syllabus: {problems} differences")
sys.exit(1 if problems else 0)
