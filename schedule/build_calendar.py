#!/usr/bin/env python3
"""Build the MATH 341 course calendar from schedule/calendar.yml (ported from MATH 114's builder).

Outputs (paths relative to the website project root):
  _calendar-body.md                          included by calendar.qmd (HTML table)
  downloads/MATH341_Spring2027_Calendar.ics  iCalendar file (import or subscribe)
  <tex-dir>/MATH341_Calendar_Spring2027.tex  printable calendar, grayscale-safe (+ PDF with --pdf)

Usage:
  python3 schedule/build_calendar.py [--tex-dir DIR] [--pdf] [--slide-dates]

Differences from MATH 114: days name notes files (`notes:`) instead of textbook sections; homework sets are
listed in calendar.yml and each topic says which set assesses it (`hw:`), with a check of the Q36 rule;
the printable calendar uses gray shades plus text labels (Q31); slide dates are rewritten only with
--slide-dates (R02.4 will switch to week labels).
"""
import re, argparse, datetime as dt, glob, html, os, shutil, subprocess, sys, tempfile
import yaml

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
CFG = os.path.join(ROOT, "schedule", "calendar.yml")
WD = {"Mon": 0, "Tue": 1, "Wed": 2, "Thu": 3, "Fri": 4, "Sat": 5, "Sun": 6}
NAME = "MATH341_Spring2027_Calendar"
TEXNAME = "MATH341_Calendar_Spring2027"


def t12(hhmm):
    h, m = map(int, hhmm.split(":"))
    return f"{(h - 1) % 12 + 1}:{m:02d}"


def dstr(d):
    return f"{d:%a %b} {d.day}"


def daterange(a, b):
    d = a
    while d <= b:
        yield d
        d += dt.timedelta(days=1)


def notes_keys(it):
    n = it.get("notes")
    if n is None:
        return []
    return [str(x) for x in (n if isinstance(n, list) else [n])]


def notes_label(it):
    ks = notes_keys(it)
    def one(k):
        # inserted sections are numbered like the site: 02_r01 -> Notes 2.5, 03_r02 -> Notes 3.6, 12_r01 -> Notes 12.5
        if k.isdigit():
            return f"Notes {int(k)}"
        m = re.fullmatch(r"(\d+)_r(\d+)", k)
        return f"Notes {int(m.group(1))}.{4 + int(m.group(2))}" if m else f"notes_{k}"
    return " / ".join(one(k) for k in ks)


# ---------------------------------------------------------------- homework
def add_homework(cfg, rows, all_days, cancelled, warnings):
    """One `hw` row per set listed in calendar.yml. A set due on a cancelled day moves to the next
    class meeting. Checks rule Q36: each topic assessed by a set is taught at least min_gap_days
    calendar days before the set is due."""
    hw = cfg.get("homework") or {}
    sets = hw.get("sets") or []
    gap = int(hw.get("min_gap_days", 0))
    active = [d for d in all_days if d not in cancelled]
    exam_days = {s["exam"]["date"] for s in cfg["segments"] if s.get("exam")}
    topics = {}
    for r in rows:
        if r["kind"] == "topic":
            topics.setdefault(str(r["item"].get("hw", "")), []).append(r)
    for s in sets:
        due, moved = s["due"], False
        if due in cancelled:
            nxt = [d for d in active if d > due]
            if nxt:
                due, moved = nxt[0], "class cancelled on the original due date"
        if due in exam_days:
            warnings.append(f"HW {s['n']} is due on an exam day ({due})")
        trs = topics.get(str(s["n"]), [])
        if not trs:
            warnings.append(f"HW {s['n']}: no topics are assigned to it (hw: {s['n']})")
        for r in trs:
            if (due - r["date"]).days < gap:
                warnings.append(f"HW {s['n']} (due {dstr(due)}) includes a topic taught {dstr(r['date'])}, less than {gap} days before: {r['item']['title']}")
        covers = []
        for r in trs:
            lab = notes_label(r["item"])
            if lab and lab not in covers:
                covers.append(lab)
        rows.append({"date": due, "kind": "hw", "item": {"n": s["n"], "covers": covers, "topics": [r["item"]["title"] for r in trs],
                     "lab": s.get("lab"), "note": s.get("note"), "moved": moved}, "seg": None, "exam": None})
    known = {str(s["n"]) for s in sets} | {"practice", ""}
    for k in topics:
        if k not in known:
            warnings.append(f"topics assigned to unknown homework set '{k}'")


# ---------------------------------------------------------------- schedule
def build(cfg):
    warnings = []
    meet = {WD[x] for x in cfg["meeting"]["days"]}
    breaks = cfg["no_class"]
    in_break = lambda d: any(b["start"] <= d <= b["end"] for b in breaks)
    cancelled = {c["date"]: c.get("reason", "Class cancelled") for c in (cfg.get("cancelled") or [])}
    notes = cfg.get("date_notes") or {}

    all_days = [d for d in daterange(cfg["first_day"], cfg["last_day"]) if d.weekday() in meet and not in_break(d)]
    active = [d for d in all_days if d not in cancelled]
    for c in cancelled:
        if c not in all_days:
            warnings.append(f"cancelled date {c} is not a scheduled class day (ignored)")

    rows = []  # chronological rows
    carry = []
    prev_exam = cfg["first_day"] - dt.timedelta(days=1)
    segs = cfg["segments"]
    for si, seg in enumerate(segs):
        ex = seg.get("exam")
        end = ex["date"] if ex else cfg["last_day"] + dt.timedelta(days=1)
        days = [d for d in active if prev_exam < d < end]
        if ex and ex["date"] in cancelled:
            warnings.append(f"{ex['label']} ({ex['date']}) falls on a cancelled day: set a new exam date in calendar.yml")
        if ex and ex["date"] not in all_days:
            warnings.append(f"{ex['label']} date {ex['date']} is not a regular class day")
        items = [dict(i, type=i.get("type", "topic")) for i in seg["items"]]
        items = [dict(c, carried=True) for c in carry] + items
        carry = []
        review = None
        if items and items[-1]["type"] == "review":
            review = items.pop()
        n = len(days) - (1 if review else 0)
        # drop flex (latest first) if too many items
        while len(items) > n:
            idx = [k for k, i in enumerate(items) if i["type"] == "flex"]
            if not idx:
                break
            items.pop(idx[-1])
        # spill content past the exam if still too many
        while len(items) > n:
            spill = items.pop()
            if si + 1 < len(segs):
                carry.insert(0, spill)
                warnings.append(f"{spill_name(spill)} no longer fits before {ex['label'] if ex else 'the end'}: moved after it")
            else:
                warnings.append(f"{spill_name(spill)} no longer fits before the last day of class and was dropped")
        while len(items) < n:
            items.append({"type": "flex", "extra": True})
        if review:
            items.append(review)
        for d, it in zip(days, items):
            r = {"date": d, "kind": it["type"], "item": it, "seg": seg, "exam": ex}
            rows.append(r)
        if ex:
            rows.append({"date": ex["date"], "kind": "exam", "item": {}, "seg": seg, "exam": ex})
            prev_exam = ex["date"]
    for c, reason in cancelled.items():
        if c in all_days:
            rows.append({"date": c, "kind": "cancelled", "item": {"reason": reason}, "seg": None, "exam": None})
    for b in breaks:
        rows.append({"date": b["start"], "kind": "break", "item": b, "seg": None, "exam": None})
    add_homework(cfg, rows, all_days, cancelled, warnings)
    kindorder = {"break": 0, "cancelled": 1, "hw": 3}
    rows.sort(key=lambda r: (r["date"], kindorder.get(r["kind"], 2)))
    for r in rows:
        r["note"] = None if r["kind"] == "hw" else notes.get(r["date"])
    # exam days that have no matching class day still appear (already added)
    return rows, warnings, all_days


def spill_name(it):
    return (notes_label(it) + ": " + it.get("title", "")) if it.get("notes") else "a flex/review item"


def week_start(d):
    return d - dt.timedelta(days=d.weekday())


# notes file -> worked-examples page (examples are numbered differently from the notes)
EXAMPLES = {"01": "examples_01.qmd", "02": "examples_02.qmd", "02_r01": "examples_02_r01.qmd",
            "03_r02": "examples_03.qmd", "04": "examples_03.qmd", "05": "examples_04.qmd",
            "06": "examples_05.qmd", "07": "examples_06.qmd", "08": "examples_06.qmd",
            "09": "examples_07.qmd", "10": "examples_08.qmd", "11": "examples_09.qmd",
            "12": "examples_10.qmd", "12_r01": "examples_11.qmd", "13": "examples_10.qmd"}

# ----------------------------------------------------------------- labels
def links_for(r):
    """Return list of (text, relative_html_path) for files that exist."""
    out = []
    it, ex = r["item"], r["exam"]
    if r["kind"] == "topic":
        for k in notes_keys(it):
            lab = notes_label({"notes": k})
            if os.path.exists(os.path.join(ROOT, f"notes_{k}.qmd")):
                out.append((lab, f"notes_{k}.html"))
            if os.path.exists(os.path.join(ROOT, f"notes_{k}_slides.qmd")):
                out.append(("Slides", f"notes_{k}_slides.html"))
        # extra links for the day, e.g. a practice set or handout (R16.13): extra: [{text: ..., href: ...}]
        for x in it.get("extra", []) or []:
            if os.path.exists(os.path.join(ROOT, x["href"])):
                out.append((x["text"], x["href"]))
        # worked-examples page for the day's notes (R16.8); listed once per day
        for k in notes_keys(it):
            ex_page = EXAMPLES.get(k)
            if ex_page and os.path.exists(os.path.join(ROOT, ex_page)) and ("Examples", ex_page.replace(".qmd", ".html")) not in out:
                out.append(("Examples", ex_page.replace(".qmd", ".html")))
    elif r["kind"] in ("review", "exam"):
        # review and exam days link the review page, study guide and formula sheet (R16.8)
        rv = it.get("review") or (ex or {}).get("review")
        if rv:
            out.append(("Review", rv.replace(".qmd", ".html")))
        for key, label in (("guide", "Study guide"), ("sheet", "Formula sheet")):
            p = (ex or {}).get(key)
            if p and os.path.exists(os.path.join(ROOT, p)):
                out.append((label, p))
    return out


def describe(r):
    """(notes label, title)"""
    k, it, ex = r["kind"], r["item"], r["exam"]
    if k == "topic":
        t = it["title"]
        if it.get("carried"):
            t += " (carried over)"
        return notes_label(it), t
    if k == "flex":
        return "", it.get("label") or "Flex day: catch-up, extra practice, or a weather buffer"
    if k == "review":
        return "", it.get("label") or (f"Review for {ex['label']}" if ex else "Review")
    if k == "exam":
        cov = re.search(r"\((.*)\)", r["seg"]["name"])
        return "", f"{ex['label'].upper()} (in class)" + (f": covers {cov.group(1)}" if cov else "")
    if k == "cancelled":
        return "", f"NO CLASS: {it['reason']}"
    if k == "break":
        return "", it["label"]
    if k == "hw":
        return f"HW {it['n']}", "Homework due"
    return "", ""


def hw_text(it):
    s = "Covers " + ", ".join(it["covers"]) if it["covers"] else ""
    if it.get("lab"):
        s += ("; includes " if s else "Includes ") + it["lab"]
    if it.get("note"):
        s += f" ({it['note']})"
    return s


# -------------------------------------------------------------------- HTML
CSS = """<style>
.cal-week{margin-top:1.4em}
table.cal{width:100%;border-collapse:collapse;font-size:.95em}
table.cal th,table.cal td{padding:.4em .6em;border-bottom:1px solid rgba(128,128,128,.35);vertical-align:top;text-align:left}
table.cal th{border-bottom:2px solid rgba(128,128,128,.7)}
table.cal td.d{white-space:nowrap;font-weight:600}
table.cal td.s{white-space:nowrap}
table.cal tr.exam td{background:rgba(213,94,0,.22);font-weight:700;border-top:2px solid currentColor;border-bottom:2px solid currentColor}
table.cal tr.review td{background:rgba(230,159,0,.18)}
table.cal tr.flex td{background:rgba(128,128,128,.12);font-style:italic}
table.cal tr.cancelled td{background:rgba(204,121,167,.25);font-weight:600}
.sg{font-size:.88em;opacity:.85}\ntable.cal tr.hw td{background:rgba(0,158,115,.15)}\ntable.cal tr.break td{background:rgba(0,114,178,.18);font-weight:600;text-align:center}
table.cal tr.past td{opacity:.55}
table.cal tr.today td{outline:3px solid #0072b2;outline-offset:-3px}
table.cal .nt{font-size:.9em}
.cal-meta{margin:.5em 0 1em}
</style>"""

JS = """<script>
(function(){
  var now=new Date(), y=now.getFullYear(), m=('0'+(now.getMonth()+1)).slice(-2), d=('0'+now.getDate()).slice(-2);
  var today=y+'-'+m+'-'+d, firstFuture=null;
  document.querySelectorAll('table.cal tr[data-date]').forEach(function(tr){
    var dd=tr.getAttribute('data-date');
    if(dd<today){tr.classList.add('past');}
    else if(dd===today){tr.classList.add('today'); firstFuture=firstFuture||tr;}
    else if(!firstFuture){firstFuture=tr;}
  });
  var btn=document.getElementById('cal-jump');
  if(btn&&firstFuture){btn.style.display='inline';btn.addEventListener('click',function(e){e.preventDefault();firstFuture.scrollIntoView({behavior:'smooth',block:'center'});});}
})();
</script>"""


def html_body(cfg, rows, built):
    e = html.escape
    weeks = {}
    for r in rows:
        weeks.setdefault(week_start(r["date"]), []).append(r)
    out = [CSS]
    out.append(f'<p class="cal-meta">Meets <b>{", ".join(cfg["meeting"]["days"])}</b>, '
               f'{t12(cfg["meeting"]["start"])}&ndash;{t12(cfg["meeting"]["end"])} a.m., room <b>{e(cfg["meeting"]["room"])}</b>. '
               f'Last updated {built:%B} {built.day}, {built.year}. '
               f'<a id="cal-jump" href="#" style="display:none">Jump to today</a></p>')
    num = 0
    for ws in sorted(weeks):
        wr = weeks[ws]
        has_class = any(r["kind"] in ("topic", "flex", "review", "exam", "cancelled") for r in wr)
        if has_class:
            num += 1
            title = f"Week {num}: {dstr(max(ws, wr[0]['date']))} &ndash; {dstr(min(ws + dt.timedelta(days=4), cfg['last_day']))}"
        else:
            title = "Break"
        out.append(f'<h3 class="cal-week">{title}</h3>')
        out.append('<table class="cal"><thead><tr><th>Date</th><th>Notes</th><th>Topic</th><th>Materials and notes</th></tr></thead><tbody>')
        for r in wr:
            sec, text = describe(r)
            ds = dstr(r["date"])
            if r["kind"] == "break":
                b = r["item"]
                ds = f'{dstr(b["start"])} &ndash; {dstr(b["end"])}'
                out.append(f'<tr class="break" data-date="{b["end"]}"><td colspan="4">{e(b["label"])}: {ds}</td></tr>')
                continue
            if r["kind"] == "hw":
                it = r["item"]
                lines = e(hw_text(it))
                mv = f' ({it["moved"]})' if it["moved"] else ""
                out.append(f'<tr class="hw" data-date="{r["date"]}"><td class="d"></td><td class="s">HW {it["n"]} due{mv}</td><td colspan="2">{lines}</td></tr>')
                continue
            parts = [f'<a href="{p}">{e(t)}</a>' for t, p in links_for(r)]
            nt = ' &middot; '.join(parts)
            if r["note"]:
                nt = (nt + "<br>" if nt else "") + f'<span class="nt">{e(r["note"])}</span>'
            if r["kind"] == "cancelled" and r["note"] is None:
                pass
            out.append(f'<tr class="{r["kind"]}" data-date="{r["date"]}"><td class="d">{ds}</td><td class="s">{e(sec)}</td><td>{e(text)}</td><td>{nt}</td></tr>')
        out.append('</tbody></table>')
    fe = cfg["final_exam"]
    out.append(f'<h3 class="cal-week">Final exam</h3><table class="cal"><tbody><tr class="exam" data-date="2027-05-17"><td class="d">{e(fe["label"])}</td>'
               f'<td colspan="3">{e(fe["window"])}'
               + (f' &middot; <a href="{fe["review"].replace(".qmd", ".html")}">Review</a>' if fe.get("review") else "")
               + (f' &middot; <a href="{fe["sheet"]}">Formula sheet</a>' if fe.get("sheet") else "") + '</td></tr></tbody></table>')
    out.append(JS)
    return "```{=html}\n" + "\n".join(out) + "\n```\n"


# --------------------------------------------------------------------- ICS
def ics_escape(s):
    return s.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,").replace("\n", "\\n")


def fold(line):
    b = line.encode("utf-8")
    if len(b) <= 74:
        return line
    out, cur = [], b""
    for ch in line:
        c = ch.encode("utf-8")
        if len(cur) + len(c) > 73:
            out.append(cur.decode("utf-8")); cur = b""
        cur += c
    out.append(cur.decode("utf-8"))
    return "\r\n ".join(out)


def make_ics(cfg, rows):
    m = cfg["meeting"]
    sh, sm = map(int, m["start"].split(":"))
    eh, em = map(int, m["end"].split(":"))
    L = ["BEGIN:VCALENDAR", "VERSION:2.0", f"PRODID:-//{cfg['course']}//{cfg['term']}//EN", "CALSCALE:GREGORIAN",
         f"X-WR-CALNAME:{ics_escape(cfg['course'] + ' ' + cfg['term'])}", f"X-WR-TIMEZONE:{m['timezone']}",
         "BEGIN:VTIMEZONE", "TZID:America/New_York",
         "BEGIN:DAYLIGHT", "TZOFFSETFROM:-0500", "TZOFFSETTO:-0400", "TZNAME:EDT", "DTSTART:19700308T020000", "RRULE:FREQ=YEARLY;BYMONTH=3;BYDAY=2SU", "END:DAYLIGHT",
         "BEGIN:STANDARD", "TZOFFSETFROM:-0400", "TZOFFSETTO:-0500", "TZNAME:EST", "DTSTART:19701101T020000", "RRULE:FREQ=YEARLY;BYMONTH=11;BYDAY=1SU", "END:STANDARD",
         "END:VTIMEZONE"]
    stamp = dt.datetime.utcnow().strftime("%Y%m%dT%H%M%SZ")
    for r in rows:
        if r["kind"] in ("cancelled", "break"):
            continue
        if r["kind"] == "hw":
            it = r["item"]; d = r["date"]
            body = hw_text(it)
            L += ["BEGIN:VEVENT", f"UID:{d:%Y%m%d}-hw@math341-{cfg['term'].replace(' ', '').lower()}", f"DTSTAMP:{stamp}",
                  f"DTSTART;VALUE=DATE:{d:%Y%m%d}", f"DTEND;VALUE=DATE:{(d + dt.timedelta(days=1)):%Y%m%d}",
                  f"SUMMARY:{ics_escape('MATH 341: Homework ' + str(it['n']) + ' due')}",
                  "DESCRIPTION:" + ics_escape(body), "END:VEVENT"]
            continue
        sec, text = describe(r)
        if r["kind"] == "topic":
            summ = (f"{sec}: " if sec else "") + text
        elif r["kind"] == "exam":
            summ = r["exam"]["label"].upper()
        elif r["kind"] == "flex":
            summ = "Flex day"
        else:
            summ = text
        summ = "MATH 341: " + summ
        desc = []
        for t, p in links_for(r):
            desc.append(f"{t}: {cfg['site_url']}/{p}")
        if r["note"]:
            desc.append(r["note"])
        d = r["date"]
        L += ["BEGIN:VEVENT", f"UID:{d:%Y%m%d}-{r['kind']}@math341-{cfg['term'].replace(' ', '').lower()}",
              f"DTSTAMP:{stamp}",
              f"DTSTART;TZID={m['timezone']}:{d:%Y%m%d}T{sh:02d}{sm:02d}00",
              f"DTEND;TZID={m['timezone']}:{d:%Y%m%d}T{eh:02d}{em:02d}00",
              f"SUMMARY:{ics_escape(summ)}", f"LOCATION:{ics_escape(m['room'])}"]
        if desc:
            L.append("DESCRIPTION:" + ics_escape("\n".join(desc)))
        L.append("END:VEVENT")
    L.append("END:VCALENDAR")
    return "\r\n".join(fold(x) for x in L) + "\r\n"


# --------------------------------------------------------------------- TeX
def tex_escape(s):
    for a, b in [("\\", r"\textbackslash{}"), ("&", r"\&"), ("%", r"\%"), ("$", r"\$"), ("#", r"\#"), ("_", r"\_"), ("{", r"\{"), ("}", r"\}"), ("~", r"\textasciitilde{}"), ("^", r"\textasciicircum{}")]:
        s = s.replace(a, b)
    return s.replace("--", "{--}")


def make_tex(cfg, rows, built):
    m = cfg["meeting"]
    weeks = {}
    for r in rows:
        weeks.setdefault(week_start(r["date"]), []).append(r)
    T = tex_escape
    out = [r"""\documentclass[10pt]{article}
\usepackage[letterpaper,margin=0.7in,top=0.8in,bottom=0.8in]{geometry}
\usepackage{fontspec}
\IfFontExistsTF{Times New Roman}{\setmainfont{Times New Roman}}{\setmainfont{TeX Gyre Termes}}
\usepackage[table]{xcolor}
\usepackage{longtable,array,booktabs,fancyhdr,hyperref,needspace}
\hypersetup{colorlinks=true,urlcolor=black,linkcolor=black}
\pagestyle{fancy}\fancyhf{}\renewcommand{\headrulewidth}{0.4pt}
"""]
    out.append(rf"\fancyhead[L]{{{T(cfg['course'])} \textperiodcentered{{}} {T(cfg['term'])}}}\fancyhead[R]{{Course calendar}}\fancyfoot[C]{{Page \thepage}}")
    out.append(r"\setlength{\parindent}{0pt}\renewcommand{\arraystretch}{1.25}")
    out.append(r"\begin{document}")
    out.append(rf"{{\Large\bfseries {T(cfg['course'])} \textemdash{{}} {T(cfg['term'])} Course Calendar}}\par\medskip")
    out.append(rf"Meets {T(', '.join(m['days']))}, {t12(m['start'])}{{--}}{t12(m['end'])} a.m., room {T(m['room'])}. Last updated {built:%B} {built.day}, {built.year}. "
               rf"\textbf{{This calendar is a plan:}} the current version, with links to the notes and slides, is at \href{{{cfg['site_url']}/calendar.html}}{{{T(cfg['site_url'].replace('https://',''))}/calendar.html}}.\par\medskip")
    out.append(r"{\footnotesize Shading (prints in grayscale): \colorbox{black!30}{\textbf{EXAM}}\ \colorbox{black!15}{Review}\ \colorbox{black!7}{\textit{Flex day}}\ \colorbox{black!7}{\textbf{NO CLASS}}\ \colorbox{black!7}{Break}\ \colorbox{black!4}{Homework due}}\par\medskip")
    out.append(r"\begin{longtable}{@{}p{0.9in}p{0.8in}p{3.0in}p{1.9in}@{}}")
    out.append(r"\toprule \textbf{Date} & \textbf{Notes} & \textbf{Topic} & \textbf{Links and dates} \\ \midrule \endhead")
    num = 0
    color = {"exam": "black!30", "review": "black!15", "flex": "black!7", "cancelled": "black!7"}
    for ws in sorted(weeks):
        wr = weeks[ws]
        if any(r["kind"] in ("topic", "flex", "review", "exam", "cancelled") for r in wr):
            num += 1
            out.append(rf"\multicolumn{{4}}{{@{{}}l}}{{\textbf{{Week {num}}} \quad {{\small {dstr(max(ws, wr[0]['date']))}{{--}}{dstr(min(ws + dt.timedelta(days=4), cfg['last_day']))}}}}} \\ \midrule")
        for r in wr:
            sec, text = describe(r)
            if r["kind"] == "hw":
                it = r["item"]
                body = T(hw_text(it))
                mv = f' ({it["moved"]})' if it["moved"] else ""
                out.append(rf"\rowcolor{{black!4}} & \textbf{{HW {it['n']} due}}{T(mv)} & \multicolumn{{2}}{{p{{4.9in}}}}{{\small {body}}} \\")
                continue
            if r["kind"] == "break":
                b = r["item"]
                out.append(rf"\rowcolor{{black!7}}\multicolumn{{4}}{{c}}{{\textbf{{{T(b['label'])}}}: {dstr(b['start'])}{{--}}{dstr(b['end'])}}} \\")
                continue
            notes = []
            for t, p in links_for(r):
                notes.append(rf"\href{{{cfg['site_url']}/{p}}}{{{T(t)}}}")
            n = r"; ".join(notes)
            if r["note"]:
                n = (n + r"\newline " if n else "") + r"{\small " + T(r["note"]) + "}"
            if r["kind"] == "flex":
                text = text
            cell = f"{dstr(r['date'])} & {T(sec)} & {T(text)} & {n} \\\\"
            if r["kind"] in color:
                cell = rf"\rowcolor{{{color[r['kind']]}}}" + cell
            if r["kind"] in ("exam",):
                cell = cell.replace(T(text), r"\textbf{" + T(text) + "}")
            out.append(cell)
        out.append(r"\midrule")
    fe = cfg["final_exam"]
    out.append(rf"\rowcolor{{black!30}}\textbf{{Final}} & & \textbf{{{T(fe['label'])}}} & {T(fe['window'])} \\")
    out.append(r"\bottomrule\end{longtable}\end{document}")
    return "\n".join(out) + "\n"


def week_text(days):
    """Week-level date for a notes section (Q32): 'Week of Feb 8', plus a note when it runs into a second week."""
    first, fmt = week_date(days)
    words = fmt.replace("[", "").replace("]", "")
    return words.replace("MMM D", f"{first:%b} {first.day}")


def week_date(days):
    """(Monday of the first week, Quarto date-format string). Quarto parses `date:`, so the date itself must be a
    real date (an unparseable string such as "Week of Jan 25" is read as January 25, 2001); the wording goes in
    `date-format`, with literal text in [brackets]."""
    weeks = sorted({week_start(d) for d in days})
    first = weeks[0]
    fmt = "[Week of] MMM D"
    if len(weeks) == 2:
        if weeks[1] - first == dt.timedelta(days=7):
            fmt += " [(continues the following week)]"
        else:
            fmt += f" [(continues the week of {weeks[1]:%b} {weeks[1].day})]"
    elif len(weeks) > 2:
        fmt += f" [(continues through the week of {weeks[-1]:%b} {weeks[-1].day})]"
    return first, fmt


def note_dates(rows, cfg, write=False):
    """Q32 / R02.4: give every notes_*.qmd and notes_*_slides.qmd a week-level `date:` line from the calendar.
    Long-form notes also get `language: {title-block-published: "Taught"}` so the title block reads
    'Taught: Week of ...'. Returns (changed, mismatched, unscheduled, missing_files).
    write=False only checks; write=True rewrites the front matter of files whose date line is out of date."""
    keydays = {}
    for r in rows:
        if r["kind"] == "topic":
            for k in notes_keys(r["item"]):
                keydays.setdefault(k, []).append(r["date"])
    skip = {str(k) for k in (cfg.get("dates_skip") or [])}
    changed, mismatched, unscheduled = [], [], []
    seen = set()
    for f in sorted(glob.glob(os.path.join(ROOT, "notes_*.qmd"))):
        base = os.path.basename(f)
        slides = base.endswith("_slides.qmd")
        k = base[len("notes_"):-len("_slides.qmd") if slides else -len(".qmd")]
        seen.add(k)
        if k in skip:
            continue
        if k not in keydays:
            unscheduled.append(base)
            continue
        txt = open(f, encoding="utf-8").read()
        head_end = txt.index("\n---", 3)
        head, rest = txt[:head_end], txt[head_end:]
        monday, fmt = week_date(keydays[k])
        new_date = f'date: {monday.isoformat()}\ndate-format: "{fmt}"'
        head2 = re.sub(r"(?m)^date-format:.*\n?", "", head)          # rewritten together with date:
        if re.search(r"(?m)^date:.*$", head2):
            head2 = re.sub(r"(?m)^date:.*$", lambda _: new_date, head2, count=1)
        else:  # insert after subtitle (or title)
            anchor = re.search(r"(?m)^subtitle:.*$", head2) or re.search(r"(?m)^title:.*$", head2)
            head2 = head2[:anchor.end()] + "\n" + new_date + head2[anchor.end():]
        if not slides and not re.search(r"(?m)^language:", head2):
            m = re.search(r"(?m)^date-format:.*$", head2)
            head2 = head2[:m.end()] + '\nlanguage: {title-block-published: "Taught"}' + head2[m.end():]
        if head2 != head:
            mismatched.append(base)
            if write:
                open(f, "w", encoding="utf-8", newline="").write(head2 + rest)
                changed.append(base)
    missing_files = [f"notes_{k}.qmd" for k in keydays if k not in seen]
    return changed, mismatched, unscheduled, missing_files


# -------------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tex-dir", default=os.path.join(ROOT, "..", "math_341_diffeq_tex", "Calendar", "Spring2027"))
    ap.add_argument("--note-dates", "--slide-dates", dest="note_dates", action="store_true",
                    help="write week-level dates (Q32) into every notes page and slide deck")
    ap.add_argument("--check-dates", action="store_true",
                    help="only check the notes and slide dates against the calendar (no other output); exit 1 if any is out of date")
    ap.add_argument("--pdf", action="store_true", help="compile the PDF with xelatex and copy it to downloads/")
    a = ap.parse_args()
    cfg = yaml.safe_load(open(CFG))
    rows, warnings, all_days = build(cfg)
    built = dt.date.today()
    if a.check_dates:
        _, mism, unsched, missing = note_dates(rows, cfg, write=False)
        for m_ in mism:
            print(f"DATES: {m_} has a date line that does not match the calendar (run build_calendar.py --note-dates)")
        for m_ in unsched:
            print(f"DATES: {m_} is not on the calendar (add it to calendar.yml, or to dates_skip)")
        for m_ in missing:
            print(f"DATES: note: {m_} is on the calendar but does not exist yet")
        if not (mism or unsched):
            print("DATES: every notes page and slide deck matches the calendar")
        sys.exit(1 if (mism or unsched) else 0)

    open(os.path.join(ROOT, "_calendar-body.md"), "w").write(html_body(cfg, rows, built))
    os.makedirs(os.path.join(ROOT, "downloads"), exist_ok=True)
    name = NAME
    open(os.path.join(ROOT, "downloads", name + ".ics"), "w", newline="").write(make_ics(cfg, rows))
    texdir = os.path.abspath(a.tex_dir)
    os.makedirs(texdir, exist_ok=True)
    texfile = os.path.join(texdir, TEXNAME + ".tex")
    open(texfile, "w").write(make_tex(cfg, rows, built))
    if a.pdf:
        if shutil.which("xelatex"):
            with tempfile.TemporaryDirectory() as td:
                for _ in range(2):
                    p = subprocess.run(["xelatex", "-interaction=nonstopmode", "-halt-on-error", "-output-directory", td, texfile], capture_output=True, text=True)
                if p.returncode != 0:
                    print(p.stdout[-1500:]); warnings.append("xelatex failed")
                else:
                    pdf = os.path.join(td, TEXNAME + ".pdf")
                    shutil.copy(pdf, os.path.join(texdir, TEXNAME + ".pdf"))
                    shutil.copy(pdf, os.path.join(ROOT, "downloads", name + ".pdf"))
        else:
            warnings.append("xelatex not found; PDF not built")
    if a.note_dates:
        ch, _, unsched, missing = note_dates(rows, cfg, write=True)
        print(f"Week dates written to {len(ch)} notes pages and slide decks.")
        for m_ in unsched:
            warnings.append(f"{m_} is not on the calendar; its date was left unchanged (add it to dates_skip if that is intended)")
    else:
        _, mism, unsched, _ = note_dates(rows, cfg, write=False)
        for m_ in mism:
            warnings.append(f"{m_}: date line out of date; run with --note-dates")
        for m_ in unsched:
            warnings.append(f"{m_} is not on the calendar")
    # text summary
    for r in rows:
        s, t = describe(r)
        print(f"{r['date']}  {r['kind']:9s} {s:12s} {t}")
    print(f"\n{len([r for r in rows if r['kind'] in ('topic','flex','review')])} class days + {len([r for r in rows if r['kind']=='exam'])} exams; "
          f"{len([r for r in rows if r['kind']=='flex'])} flex days remain.")
    for w in warnings:
        print("WARNING:", w)


if __name__ == "__main__":
    main()
