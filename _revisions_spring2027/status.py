#!/usr/bin/env python3
"""Revision tracker helper. Standard library only. Run from anywhere:
  python3 _revisions_spring2027/status.py <command> [args]

Commands
  summary                 counts by phase and status
  ready                   tasks not done whose dependencies are all done (sorted by target date)
  blocked                 tasks waiting on unfinished dependencies (and on which)
  due [days]              tasks not done with target within N days (default 14) or overdue
  show ID                 all fields of one task, with dependency status
  files TEXT              tasks whose files_modify/files_create contain TEXT
  set ID STATUS           STATUS in: todo doing review done deferred dropped
  done ID ["note"]        mark done and append a line to CHANGELOG.md
  inventory               write FILE_INVENTORY.md (files to modify / create, grouped, with tasks)
  validate                check unknown dependency IDs, duplicate IDs, cycles, bad dates/status
"""
import csv, os, sys, datetime as dt

HERE = os.path.dirname(os.path.abspath(__file__))
CSV = os.path.join(HERE, "tracker.csv")
LOG = os.path.join(HERE, "CHANGELOG.md")
STATUSES = ["todo", "doing", "review", "done", "deferred", "dropped"]
CLOSED = {"done", "dropped"}


def load():
    with open(CSV, newline="") as f:
        rows = list(csv.DictReader(f))
        cols = rows and list(rows[0].keys()) or []
    return rows, cols


def save(rows, cols):
    with open(CSV, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)


def deps(r):
    return [d.strip() for d in r["depends_on"].split(";") if d.strip()]


def index(rows):
    return {r["id"]: r for r in rows}


def unmet(r, idx):
    return [d for d in deps(r) if d in idx and idx[d]["status"] not in CLOSED]


def eff_status(r, idx):
    if r["status"] != "todo":
        return r["status"]
    return "blocked" if unmet(r, idx) else "ready"


def line(r, idx=None):
    s = eff_status(r, idx) if idx else r["status"]
    return f'{r["id"]:<7} {s:<8} {r["target"]:<10} {r["phase"]:<3} {r["effort_h"]:>3}h  {r["title"][:88]}'


def cmd_summary(rows, idx):
    phases = sorted({r["phase"] for r in rows})
    states = ["ready", "blocked", "doing", "review", "done", "deferred", "dropped"]
    print(f'{"phase":<6}' + "".join(f"{s:>10}" for s in states) + f'{"hours left":>12}')
    tot = 0
    for p in phases:
        rs = [r for r in rows if r["phase"] == p]
        cnt = {s: sum(1 for r in rs if eff_status(r, idx) == s) for s in states}
        hrs = sum(float(r["effort_h"] or 0) for r in rs if r["status"] not in CLOSED)
        tot += hrs
        print(f"{p:<6}" + "".join(f"{cnt[s]:>10}" for s in states) + f"{hrs:>12.0f}")
    print(f"\nTotal tasks: {len(rows)}   Estimated hours remaining: {tot:.0f} (rough, unvalidated estimates)")


def cmd_ready(rows, idx):
    rs = sorted([r for r in rows if eff_status(r, idx) == "ready"], key=lambda r: (r["target"], r["id"]))
    print("Ready to start (dependencies done):")
    for r in rs:
        print(" ", line(r, idx))
    if not rs:
        print("  (none)")


def cmd_blocked(rows, idx):
    for r in sorted(rows, key=lambda r: (r["target"], r["id"])):
        if eff_status(r, idx) == "blocked":
            print(line(r, idx))
            print(f'        waiting on: {", ".join(unmet(r, idx))}')


def cmd_due(rows, idx, days=14):
    today = dt.date.today()
    lim = today + dt.timedelta(days=days)
    print(f"Target date on or before {lim} (today {today}); overdue marked *")
    for r in sorted(rows, key=lambda r: (r["target"], r["id"])):
        if r["status"] in CLOSED or not r["target"]:
            continue
        d = dt.date.fromisoformat(r["target"])
        if d <= lim:
            print("*" if d < today else " ", line(r, idx))


def cmd_show(rows, idx, i):
    r = idx.get(i)
    if not r:
        sys.exit(f"unknown task {i}")
    for k, v in r.items():
        print(f"{k:>13}: {v}")
    print(f"{'effective':>13}: {eff_status(r, idx)}")
    for d in deps(r):
        print(f"{'dep':>13}: {d} [{idx[d]['status'] if d in idx else 'UNKNOWN'}] {idx[d]['title'][:70] if d in idx else ''}")
    print("\nSpec: see SPECS.md under", r["rev"])


def cmd_files(rows, idx, text):
    t = text.lower()
    hits = []
    for r in rows:
        for col in ("files_modify", "files_create"):
            for f in r[col].split(";"):
                if t in f.lower():
                    hits.append((f.strip(), col.split("_")[1], r))
    if not hits:
        print("no tasks mention", text)
    for f, kind, r in sorted(hits, key=lambda h: (h[0], h[2]["target"])):
        print(f'{f:<55} {kind:<7} {r["id"]:<7} {r["target"]} {eff_status(r, idx)}')


def cmd_set(rows, cols, idx, i, s):
    if s not in STATUSES:
        sys.exit("status must be one of " + ", ".join(STATUSES))
    if i not in idx:
        sys.exit(f"unknown task {i}")
    idx[i]["status"] = s
    save(rows, cols)
    print(f"{i} -> {s}")


def cmd_done(rows, cols, idx, i, note=""):
    cmd_set(rows, cols, idx, i, "done")
    entry = f'| {dt.date.today()} | {i} | {idx[i]["title"][:80]}{": " + note if note else ""} | |\n'
    with open(LOG, "a") as f:
        f.write(entry)
    print("changelog line added; add the commit hash by hand when committed")


def cmd_validate(rows, idx):
    bad = 0
    ids = [r["id"] for r in rows]
    for i in {x for x in ids if ids.count(x) > 1}:
        print("duplicate id", i); bad += 1
    for r in rows:
        if r["status"] not in STATUSES:
            print(r["id"], "bad status", r["status"]); bad += 1
        if r["target"]:
            try: dt.date.fromisoformat(r["target"])
            except ValueError: print(r["id"], "bad target date", r["target"]); bad += 1
        for d in deps(r):
            if d not in idx:
                print(r["id"], "unknown dependency", d); bad += 1
            elif idx[d]["target"] and r["target"] and idx[d]["target"] > r["target"]:
                print(r["id"], f'target {r["target"]} is earlier than dependency {d} ({idx[d]["target"]})'); bad += 1
    # cycle check
    state = {}
    def visit(n, path):
        nonlocal bad
        if state.get(n) == 1:
            print("cycle:", " -> ".join(path + [n])); bad += 1; return
        if state.get(n) == 2 or n not in idx: return
        state[n] = 1
        for d in deps(idx[n]): visit(d, path + [n])
        state[n] = 2
    for n in idx: visit(n, [])
    print("validate:", "OK" if not bad else f"{bad} problem(s)")


def cmd_inventory(rows, idx):
    mod, new = {}, {}
    for r in rows:
        for col, d in (("files_modify", mod), ("files_create", new)):
            for f in r[col].split(";"):
                f = f.strip()
                if f:
                    d.setdefault(f, []).append(r["id"])
    out = ["# File inventory (generated by `status.py inventory`; do not edit by hand)\n",
           "Paths are relative to the repo root; the task's `repo` column says which repo (web = math_341_diffeq, tex = math_341_diffeq_tex).",
           "Fall-era files that no task lists are left unchanged (kept as the Fall 2026 record).\n",
           "## Existing files to modify\n", "| File | Tasks |", "|---|---|"]
    for f in sorted(mod): out.append(f"| `{f}` | {', '.join(sorted(set(mod[f])))} |")
    out += ["", "## New files to create\n", "| File | Task |", "|---|---|"]
    for f in sorted(new): out.append(f"| `{f}` | {', '.join(sorted(set(new[f])))} |")
    multi = [f for f in mod if len(set(mod[f])) > 1]
    out += ["", "## Files touched by more than one task (batch these edits)\n", "| File | Tasks |", "|---|---|"]
    for f in sorted(multi): out.append(f"| `{f}` | {', '.join(sorted(set(mod[f])))} |")
    open(os.path.join(HERE, "FILE_INVENTORY.md"), "w").write("\n".join(out) + "\n")
    print(f"FILE_INVENTORY.md written: {len(mod)} to modify, {len(new)} to create, {len(multi)} multi-task files")


def main():
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help", "help"):
        print(__doc__); return
    rows, cols = load(); idx = index(rows)
    c = a[0]
    if c == "summary": cmd_summary(rows, idx)
    elif c == "ready": cmd_ready(rows, idx)
    elif c == "blocked": cmd_blocked(rows, idx)
    elif c == "due": cmd_due(rows, idx, int(a[1]) if len(a) > 1 else 14)
    elif c == "show" and len(a) > 1: cmd_show(rows, idx, a[1])
    elif c == "files" and len(a) > 1: cmd_files(rows, idx, a[1])
    elif c == "set" and len(a) > 2: cmd_set(rows, cols, idx, a[1], a[2])
    elif c == "done" and len(a) > 1: cmd_done(rows, cols, idx, a[1], a[2] if len(a) > 2 else "")
    elif c == "inventory": cmd_inventory(rows, idx)
    elif c == "validate": cmd_validate(rows, idx)
    else: print(__doc__)

main()
