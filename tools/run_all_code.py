#!/usr/bin/env python3
"""Run every Python code block of the course website and every lab notebook, with the Python you run
this script with, and report any that fail. Use it to check that the course code works with a given set
of package versions, for example Colab's (see README "Keeping the versions in step with Colab").

Usage (from the repository root):
    python3 tools/run_all_code.py                 # all pages (*.qmd) and labs (notebooks/lab*.ipynb)
    python3 tools/run_all_code.py notes_10.qmd    # only the files named

Each page runs in its own process, code blocks in order (as Quarto runs them), with matplotlib's Agg
backend; blocks marked `#| eval: false` are skipped and `#| error: true` blocks may fail. Lines starting
with ! or % in notebooks (shell and magic commands) are skipped. Lab notebooks run in an empty temporary
folder, as in Colab. Pages run in a temporary copy of the repository (some pages save image files),
so nothing in the repository changes. Exit status 1 if any block fails. D08.
"""
import glob, json, os, re, shutil, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PY = sys.executable
args = sys.argv[1:]

def qmd_blocks(path):
    out = []
    for m in re.finditer(r"^```\{python[^}]*\}\s*\n(.*?)^```", open(path, encoding="utf-8").read(), re.S | re.M):
        body = m.group(1)
        opts = dict(re.findall(r"^#\|\s*([\w-]+):\s*(.+?)\s*$", body, re.M))
        if opts.get("eval", "true").lower() == "false":
            continue
        out.append((body, opts.get("error", "false").lower() == "true"))
    return out

def nb_blocks(path):
    nb = json.load(open(path, encoding="utf-8"))
    cells = ["".join(c["source"]) for c in nb["cells"] if c["cell_type"] == "code"]
    return [("\n".join(l for l in c.splitlines() if not l.lstrip().startswith(("!", "%"))), False) for c in cells]

def run(blocks, cwd):
    parts = ['import matplotlib; matplotlib.use("Agg")', "import matplotlib.pyplot as plt", "__errs = []"]
    for i, (body, allowed) in enumerate(blocks):
        lines = body.replace("\t", "    ").splitlines() or ["pass"]
        parts.append("try:\n" + "\n".join("    " + l for l in lines) +
                     f"\nexcept Exception as e:\n    __errs.append(({i + 1}, {allowed}, type(e).__name__ + ': ' + str(e)[:200]))")
        parts.append('plt.close("all")')
    parts.append('import json; print("@@RESULT@@" + json.dumps(__errs))')
    try:
        r = subprocess.run([PY, "-c", "\n".join(parts)], cwd=cwd, capture_output=True, text=True, timeout=900,
                           env=dict(os.environ, MPLBACKEND="Agg"))
    except subprocess.TimeoutExpired:
        return [("all", False, "timed out after 900 s")]
    out = r.stdout.split("@@RESULT@@")
    if len(out) < 2:
        return [("all", False, (r.stderr or "no output").strip().splitlines()[-1][:300])]
    return [e for e in json.loads(out[-1]) if not e[1]]

files = args or sorted(glob.glob(os.path.join(ROOT, "*.qmd"))) + sorted(glob.glob(os.path.join(ROOT, "notebooks", "lab*.ipynb")))
import importlib.metadata as md
def _version(pkg):
    try:
        return f"{pkg} {md.version(pkg)}"
    except md.PackageNotFoundError:
        return f"{pkg} (not installed)"
vers = ", ".join(_version(p) for p in ("numpy", "scipy", "matplotlib", "sympy"))
print(f"Python {sys.version.split()[0]}; {vers}\n")
WORK = tempfile.mkdtemp(prefix="run_all_code_")
shutil.copytree(ROOT, os.path.join(WORK, "repo"), ignore=shutil.ignore_patterns(".git", "_site", "_freeze", ".quarto", ".venv"))
COPY = os.path.join(WORK, "repo")
failed = total = 0
for f in files:
    path = f if os.path.isabs(f) else os.path.join(ROOT, f)
    if path.endswith(".ipynb"):
        blocks = nb_blocks(path)
        with tempfile.TemporaryDirectory() as tmp:
            errs = run(blocks, tmp)
    else:
        blocks = qmd_blocks(path)
        if not blocks:
            continue
        errs = run(blocks, COPY)
    total += 1
    failed += bool(errs)
    name = os.path.relpath(path, ROOT)
    print(f"{name:40s} {len(blocks):3d} blocks  " + ("OK" if not errs else "FAILED"), flush=True)
    for b, _, msg in errs:
        print(f"      block {b}: {msg}")
shutil.rmtree(WORK, ignore_errors=True)
print(f"\nrun_all_code: {total} files, {failed} with failures")
sys.exit(1 if failed else 0)
