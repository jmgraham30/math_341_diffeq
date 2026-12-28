#!/usr/bin/env python3
"""Check the outside (http/https) links in the course website sources. Standard library only.

Usage (from the repo root, on a computer with internet access):
    python3 tools/check_links.py              # every published .qmd file, README.md, lab notebooks, apps, videos inventory
    python3 tools/check_links.py --youtube    # only the YouTube links (the videos page check, R15.8)
    python3 tools/check_links.py --list       # list the links and where they are, without checking
    python3 tools/check_links.py index.qmd    # only the files named
    python3 tools/check_links.py --all        # also links to the course's own site, Colab and GitHub raw files
    python3 tools/check_links.py --skip wikipedia.org,youtube.com   # leave out sites (already checked another way)

Each unique link is requested once (GET, browser-like User-Agent, 15 s timeout). Different sites are
checked in parallel, but each site one request at a time with a short pause, and a 429 (too many
requests) is retried after a wait, so sites such as Wikipedia do not refuse the checker. Links are
reported as OK, REDIRECT (worked, but the address moved: consider updating it), CHECK BY HAND
(401/403/429/503/999, certificate errors and timeouts: many sites refuse scripts or are slow but work in a
browser) or BROKEN (404, 410, other errors, no such host). YouTube videos are checked through YouTube's oEmbed
service, because a watch page answers 200 even for a removed video: a removed or private video is BROKEN, and
one whose owner turned off embedding is CHECK BY HAND (it still plays on YouTube, R15.8). Links to the course's own site and to Colab notebooks on main are skipped unless --all,
because they only work after the release merge. Exit status 1 if anything is BROKEN. D10.1 / D10.2.
"""
import os, re, subprocess, sys, time, urllib.request, urllib.error, urllib.parse, ssl
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
args = [a for a in sys.argv[1:] if not a.startswith("--")]
check_all = "--all" in sys.argv
only_youtube = "--youtube" in sys.argv
skip = []
if "--skip" in sys.argv:            # --skip host1,host2 : leave out links whose host ends with one of these
    i = sys.argv.index("--skip")
    skip = [h.strip().lower() for h in sys.argv[i + 1].split(",") if h.strip()] if i + 1 < len(sys.argv) else []
    args = [a for a in args if a != (sys.argv[i + 1] if i + 1 < len(sys.argv) else None)]
UNPUBLISHED = re.compile(r"^(solutions_\d+|select_hw_solutions)\.qmd$")   # excluded from the render (R16.2)
YT = re.compile(r"(?:youtube\.com/(?:watch\?v=|embed/|shorts/)|youtu\.be/)([A-Za-z0-9_-]{11})")
OWN = re.compile(r"math341diffeq\.netlify\.app|colab\.research\.google\.com/github/jmgraham30/math_341_diffeq/blob/main"
                 r"|raw\.githubusercontent\.com/jmgraham30/math_341_diffeq/main|localhost|example\.(com|org)")
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_0) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15"

def files():
    if args:
        return args
    out = subprocess.run(["git", "ls-files", "*.qmd", "README.md", "notebooks/*.ipynb", "apps/*.html",
                          "tools/videos_inventory.csv"], cwd=ROOT, capture_output=True, text=True).stdout
    return [f for f in out.split() if not f.startswith(("_site/", "_freeze/")) and not UNPUBLISHED.match(f)]

def trim(url):
    """Drop trailing punctuation and any ')' that does not close a '(' inside the URL (Markdown link ends)."""
    url = url.split("){")[0]            # Markdown image or link followed by Quarto attributes: ...png){width=..}
    url = url.rstrip(".,;:*!?")
    while url.endswith(")") and url.count(")") > url.count("("):
        url = url[:-1].rstrip(".,;:*!?")
    return url

def links():
    found = {}
    for f in files():
        text = open(os.path.join(ROOT, f), encoding="utf-8", errors="ignore").read()
        for m in re.finditer(r"https?://[^\s\"'<>`\]}]+", text):
            url = trim(m.group(0))
            if not check_all and OWN.search(url):
                continue
            if only_youtube and not YT.search(url):
                continue
            host = urllib.parse.urlsplit(url).netloc.lower()
            if any(host == h or host.endswith("." + h) for h in skip):
                continue
            line = text.count("\n", 0, m.start()) + 1
            found.setdefault(url, []).append(f"{f}:{line}")
    return found

def check_youtube(url, vid, tries=3):
    """A watch page answers 200 even for a removed video, so ask oEmbed: 200 playable and embeddable,
    401/403 embedding turned off (still plays on YouTube), 400/404 removed, private or wrong ID."""
    q = "https://www.youtube.com/oembed?format=json&url=" + urllib.parse.quote(f"https://www.youtube.com/watch?v={vid}", safe="")
    try:
        with urllib.request.urlopen(urllib.request.Request(q, headers={"User-Agent": UA}), timeout=15) as r:
            return "OK", f"{r.status} video"
    except urllib.error.HTTPError as e:
        if e.code == 429 and tries > 1:
            time.sleep(5); return check_youtube(url, vid, tries - 1)
        if e.code in (401, 403):
            return "CHECK BY HAND", f"{e.code} embedding off"
        if e.code in (400, 404):
            return "BROKEN", f"{e.code} video removed/private"
        return "CHECK BY HAND", str(e.code)
    except Exception as e:
        return "CHECK BY HAND", type(e).__name__ + ": " + str(getattr(e, "reason", e))[:70]

def check(url, tries=3):
    m = YT.search(url)
    if m:
        return check_youtube(url, m.group(1), tries)
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html,*/*;q=0.8"})
    try:
        with urllib.request.urlopen(req, timeout=15, context=ssl.create_default_context()) as r:
            final = r.geturl()
            moved = final.rstrip("/") != url.rstrip("/") and urllib.parse.urlsplit(final).netloc != urllib.parse.urlsplit(url).netloc
            return ("REDIRECT", f"{r.status} -> {final}") if moved else ("OK", str(r.status))
    except urllib.error.HTTPError as e:
        if e.code == 429 and tries > 1:
            wait = e.headers.get("Retry-After", "")
            time.sleep(min(int(wait), 30) if wait.isdigit() else 5)
            return check(url, tries - 1)
        if e.code in (401, 403, 405, 406, 429, 503, 999):
            return "CHECK BY HAND", str(e.code)
        return "BROKEN", str(e.code)
    except Exception as e:
        reason = str(getattr(e, "reason", e))
        if "CERTIFICATE" in reason.upper() or isinstance(e, TimeoutError) or "timed out" in reason:
            return "CHECK BY HAND", type(e).__name__ + ": " + reason[:70]
        return "BROKEN", type(e).__name__ + ": " + reason[:80]

def check_host(urls):
    """One site, one link at a time. If the site keeps refusing (429, too many requests) on two links in a row,
    stop waiting on it: its remaining links are reported CHECK BY HAND (rate-limited) instead of retried."""
    out = {}; refused = 0
    for u in urls:
        if refused >= 2:
            out[u] = ("CHECK BY HAND", "429 site limiting requests; not retried")
        else:
            out[u] = check(u)
            refused = refused + 1 if out[u][1].startswith("429") else 0
            time.sleep(0.5)
        with LOCK:
            DONE[0] += 1
            if DONE[0] % 10 == 0 or DONE[0] == TOTAL[0]:
                print(f"  ... {DONE[0]} of {TOTAL[0]} checked", flush=True)
    return out

import urllib.parse, threading
LOCK = threading.Lock(); DONE = [0]; TOTAL = [0]
found = links()
if "--list" in sys.argv:            # print the links (and where) without checking them
    for u in sorted(found):
        print(u, " ".join(found[u]))
    sys.exit(0)
TOTAL[0] = len(found)
print(f"checking {len(found)} unique links" + (f" (skipping {', '.join(skip)})" if skip else "") + " ...", flush=True)
by_host = {}
for u in found:
    by_host.setdefault(urllib.parse.urlsplit(u).netloc.lower(), []).append(u)
results = {}
with ThreadPoolExecutor(8) as ex:
    for part in ex.map(check_host, by_host.values()):
        results.update(part)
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
