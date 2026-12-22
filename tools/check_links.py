#!/usr/bin/env python3
"""Check the outside (http/https) links in the course website sources. Standard library only.

Usage (from the repo root, on a computer with internet access):
    python3 tools/check_links.py              # every tracked .qmd file and README.md
    python3 tools/check_links.py index.qmd    # only the files named
    python3 tools/check_links.py --all        # also links to the course's own site, Colab and GitHub raw files

Each unique link is requested once (GET, browser-like User-Agent, 15 s timeout, 8 at a time) and
reported as OK, REDIRECT (worked, but the address moved: consider updating it), CHECK BY HAND
(403/429/999: many sites refuse scripts but work in a browser) or BROKEN (404, 410, 5xx, no
connection). Links to the course's own site and to Colab notebooks on main are skipped unless --all,
because they only work after the release merge. Exit status 1 if anything is BROKEN. D10.1 / D10.2.
"""
import os, re, subprocess, sys, urllib.request, urllib.error, ssl
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
args = [a for a in sys.argv[1:] if not a.startswith("--")]
check_all = "--all" in sys.argv
OWN = re.compile(r"math341diffeq\.netlify\.app|colab\.research\.google\.com/github/jmgraham30/math_341_diffeq/blob/main"
                 r"|raw\.githubusercontent\.com/jmgraham30/math_341_diffeq/main|localhost|example\.(com|org)")
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_0) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15"

def files():
    if args:
        return args
    out = subprocess.run(["git", "ls-files", "*.qmd", "README.md"], cwd=ROOT, capture_output=True, text=True).stdout
    return [f for f in out.split() if not f.startswith(("_site/", "_freeze/"))]

def links():
    found = {}
    for f in files():
        text = open(os.path.join(ROOT, f), encoding="utf-8", errors="ignore").read()
        for m in re.finditer(r"https?://[^\s)\"'<>`\]}]+", text):
            url = m.group(0).rstrip(".,;:*!?")
            if not check_all and OWN.search(url):
                continue
            line = text.count("\n", 0, m.start()) + 1
            found.setdefault(url, []).append(f"{f}:{line}")
    return found

def check(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html,*/*;q=0.8"})
    try:
        with urllib.request.urlopen(req, timeout=15, context=ssl.create_default_context()) as r:
            final = r.geturl()
            moved = final.rstrip("/") != url.rstrip("/") and urllib.parse.urlsplit(final).netloc != urllib.parse.urlsplit(url).netloc
            return ("REDIRECT", f"{r.status} -> {final}") if moved else ("OK", str(r.status))
    except urllib.error.HTTPError as e:
        if e.code in (401, 403, 405, 406, 429, 999):
            return "CHECK BY HAND", str(e.code)
        return "BROKEN", str(e.code)
    except Exception as e:
        return "BROKEN", type(e).__name__ + ": " + str(getattr(e, "reason", e))[:80]

import urllib.parse
found = links()
print(f"checking {len(found)} unique links ...", flush=True)
with ThreadPoolExecutor(8) as ex:
    results = dict(zip(found, ex.map(check, found)))
order = ["BROKEN", "CHECK BY HAND", "REDIRECT", "OK"]
for status in order[:-1]:
    hits = [u for u in found if results[u][0] == status]
    if hits:
        print(f"\n{status} ({len(hits)})")
        for u in sorted(hits):
            where = ", ".join(found[u][:3]) + (" ..." if len(found[u]) > 3 else "")
            print(f"  {results[u][1]:>8}  {u}\n            in {where}")
counts = {s: sum(r[0] == s for r in results.values()) for s in order}
print("\ncheck_links: " + ", ".join(f"{counts[s]} {s.lower()}" for s in order))
sys.exit(1 if counts["BROKEN"] else 0)
