#!/usr/bin/env python3
"""Grayscale check for MATH 341 materials (F06, Q31: everything printed must work in grayscale).

Usage:
  python3 tools/check_grayscale.py PATH [PATH ...] [--out DIR] [--no-previews]

PATH may be a file or a folder (searched recursively) of:
  .pdf            -> grayscale PNG previews of every page in DIR (needs `pdftoppm`; macOS: brew install poppler)
  .png/.jpg/.gif  -> grayscale preview copies in DIR (needs Pillow)
  .tex            -> flags \\textcolor, \\color, \\colorbox, \\cellcolor/\\rowcolor, colored hyperref links, xcolor without [gray]
  .qmd/.py/.ipynb -> flags light colors that vanish in print and plot calls that tell curves apart by color only

Look at the previews yourself: the script finds risky constructs; it cannot judge a figure.
Exit status 0 always; the report lists findings as  file:line: message.
"""
import argparse, json, os, re, shutil, subprocess, sys

LIGHT = r"(yellow|gold|khaki|lightgr[ae]y|lightblue|lightgreen|pink|lavender|cyan|aqua|lime|beige|wheat|#f0e442|#ffff00|#e69f00|C1|C8)"
TEX_RULES = [
    (re.compile(r"\\textcolor\{"), "\\textcolor: meaning carried by color"),
    (re.compile(r"\\color\{(?!black|white|gray|grey)"), "\\color{...}: check it reads in gray"),
    (re.compile(r"\\(colorbox|fcolorbox)\{"), "\\colorbox: check contrast in gray"),
    (re.compile(r"\\(cellcolor|rowcolor)"), "table shading: check contrast in gray"),
    (re.compile(r"colorlinks\s*=\s*true(?![^\]]*allcolors\s*=\s*black)"), "colored hyperlinks: use allcolors=black or hidelinks for print"),
]
PY_RULES = [
    (re.compile(r"""(color|c|facecolor|fc|edgecolor)\s*=\s*['"]%s['"]""" % LIGHT, re.I), "light color: may vanish in grayscale print"),
    (re.compile(r"""cmap\s*=\s*['"](jet|hsv|rainbow|gist_rainbow|Set1|Set2|tab10|tab20|Paired|Spectral)['"]"""), "colormap without monotone lightness: use cividis, viridis or Greys"),
]
PLOT_CALL = re.compile(r"\.plot\(|plt\.plot\(")
FMT = r"""['"](?:[osd^v*+xpDh<>.]?(?:--|-\.|-|:)[osd^v*+xpDh<>]?|[osd^v*+xpDh<>](?:--|-\.|-|:)?|[bgrcmykw]?(?:--|-\.|:))[bgrcmykw]?['"]"""
DISTINCT = re.compile(r"(linestyle|ls\s*=|marker|dashes|EXACT|APPROX|EQ_STYLE|FIELD|" + FMT + r")")


def tex_findings(path):
    out = []
    txt = open(path, encoding="utf-8", errors="replace").read()
    for i, line in enumerate(txt.splitlines(), 1):
        code = line.split("%")[0] if not line.lstrip().startswith("\\%") else line
        for rx, msg in TEX_RULES:
            if rx.search(code):
                out.append((i, msg))
    if re.search(r"\\usepackage(\[[^\]]*\])?\{xcolor\}", txt) and not re.search(r"\\usepackage\[[^\]]*gray[^\]]*\]\{xcolor\}", txt):
        out.append((0, "xcolor loaded without the [gray] option (consider it for print builds)"))
    return out


def code_lines(path):
    if path.endswith(".ipynb"):
        nb = json.load(open(path, encoding="utf-8"))
        lines = []
        for c in nb.get("cells", []):
            if c.get("cell_type") == "code":
                lines += "".join(c.get("source", [])).splitlines()
        return list(enumerate(lines, 1))
    lines, inside = [], path.endswith(".py")
    for i, line in enumerate(open(path, encoding="utf-8", errors="replace"), 1):
        if path.endswith(".qmd") and line.strip().startswith("```"):
            inside = not inside if not line.strip().startswith("```{=") else inside
            continue
        if inside:
            lines.append((i, line.rstrip("\n")))
    return lines


def py_findings(path):
    out = []
    lines = code_lines(path)
    for i, line in lines:
        for rx, msg in PY_RULES:
            if rx.search(line):
                out.append((i, msg))
        if PLOT_CALL.search(line) and re.search(r"(color|c)\s*=", line) and not DISTINCT.search(line):
            if "label=" in line:
                out.append((i, "labeled curve told apart by color only: add a line style or marker"))
    return out


def preview_pdf(path, outdir):
    if not shutil.which("pdftoppm"):
        return "pdftoppm not found (macOS: brew install poppler); no preview made"
    base = os.path.join(outdir, os.path.splitext(os.path.basename(path))[0])
    subprocess.run(["pdftoppm", "-gray", "-r", "60", "-png", path, base], check=False)
    return f"previews: {base}-*.png"


def preview_img(path, outdir):
    try:
        from PIL import Image
    except ImportError:
        return "Pillow not installed; no preview made"
    out = os.path.join(outdir, os.path.splitext(os.path.basename(path))[0] + "_gray.png")
    Image.open(path).convert("L").save(out)
    return f"preview: {out}"


def walk(paths):
    for p in paths:
        if os.path.isdir(p):
            for root, dirs, files in os.walk(p):
                dirs[:] = [d for d in dirs if not d.startswith((".", "_site", "_freeze", "__pycache__"))]
                for f in sorted(files):
                    yield os.path.join(root, f)
        else:
            yield p


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--out", default=os.path.join(os.getcwd(), "_grayscale_previews"))
    ap.add_argument("--no-previews", action="store_true")
    a = ap.parse_args()
    if not a.no_previews:
        os.makedirs(a.out, exist_ok=True)
    nfind = 0
    for f in walk(a.paths):
        ext = os.path.splitext(f)[1].lower()
        if ext == ".tex":
            found = tex_findings(f)
        elif ext in (".qmd", ".py", ".ipynb"):
            found = py_findings(f)
        elif ext == ".pdf" and not a.no_previews:
            print(f"{f}: {preview_pdf(f, a.out)}"); continue
        elif ext in (".png", ".jpg", ".jpeg", ".gif") and not a.no_previews:
            print(f"{f}: {preview_img(f, a.out)}"); continue
        else:
            continue
        for ln, msg in found:
            print(f"{f}:{ln}: {msg}")
        nfind += len(found)
    print(f"\n{nfind} finding(s). Check the previews by eye before printing.")


if __name__ == "__main__":
    main()
