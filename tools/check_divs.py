#!/usr/bin/env python3
"""Check fenced divs (::: boxes, callouts) in the site's .qmd files.

Quarto prints "The following string was found in the document: :::" when a box is malformed,
and the box then renders as plain text or swallows the rest of the page. This finds the causes:
  - an opening ::: line with no blank line before it (for example right after a $$ display);
  - a closing ::: with text after it on the same line;
  - a box that is never closed, or a ::: that closes nothing.
Usage (from the repo root):  python3 tools/check_divs.py [files...]   (default: every tracked page)
Exit status 1 if anything is found.
"""
import re, subprocess, sys

files = sys.argv[1:] or [f for f in subprocess.run(["git", "ls-files", "*.qmd"], capture_output=True, text=True).stdout.split()
                         if not f.startswith("_revisions")]
issues = []
for f in files:
    L = open(f, encoding="utf-8").read().split("\n")
    code, stack, start = False, [], 0
    if L and L[0].strip() == "---":                      # skip YAML front matter
        start = next((k for k in range(1, len(L)) if L[k].strip() == "---"), 0) + 1
    for i in range(start, len(L)):
        s = L[i].strip()
        if s.startswith("```"):
            code = not code; continue
        if code:
            continue
        m = re.match(r"^(:{3,})\s*(.*)$", s)
        if not m:
            continue
        rest = m.group(2)
        if rest == "":
            if stack: stack.pop()
            else: issues.append(f"{f}:{i+1}: ::: closes nothing")
        elif rest.startswith("{") or re.match(r"^[\w-]+\s*$", rest):
            prev = L[i - 1].strip() if i > start else ""
            if prev and not re.match(r"^:{3,}", prev):
                issues.append(f"{f}:{i+1}: no blank line before the opening ::: (line before: {prev[:40]!r})")
            stack.append(i + 1)
        else:
            issues.append(f"{f}:{i+1}: text after ::: on the same line: {s[:60]!r}")
            if stack: stack.pop()
    issues += [f"{f}:{n}: box opened here is never closed" for n in stack]
print("\n".join(issues) if issues else f"check_divs: {len(files)} pages, no problems")
sys.exit(1 if issues else 0)
