#!/usr/bin/env python3
"""Exam-date explorer for MATH 341 Spring 2027. Standard library only.
Edit TOPICS (class days per topic, in teaching order) and SEGMENTS (which topics each exam covers), then run:
    python3 _revisions_spring2027/exam_dates_model.py
Each segment = its content days + FLEX flex days + 1 review day + the exam day. Output: exam dates, gaps, and checks.
The day counts below are PLANNING ESTIMATES (Claude's, from Fall pacing); replace them with yours.
"""
import datetime as dt
FIRST, LAST = dt.date(2027, 1, 27), dt.date(2027, 5, 14)
NO_CLASS = [(dt.date(2027, 2, 27), dt.date(2027, 3, 7)), (dt.date(2027, 3, 25), dt.date(2027, 3, 29))]  # spring break, Easter break
MEETS = (0, 1, 2, 4)  # Mon Tue Wed Fri
MIDSEM_GRADES, WITHDRAW = dt.date(2027, 3, 17), dt.date(2027, 4, 9)
LAST_EXAM_OK = dt.date(2027, 5, 7)  # ASSUMPTION: no exams in the last week of classes (Fall syllabus has that rule); confirm for Spring

TOPICS = [  # (name, class days)
    ("N1 intro, units", 2), ("N2 slope fields, separable, linear", 4), ("notes_02_r01 numerics A", 2),
    ("N3 phase line, bifurcation", 3), ("notes_03_r01 existence/uniqueness", 1),
    ("notes_03_r02 second-order motivation", 2), ("N4 const coeff + undetermined coeff", 3), ("N5 variation of parameters, resonance", 2),
    ("N6 Laplace definition, properties", 3), ("N7 Laplace IVPs", 3), ("N8 impulses, transfer function", 2),
    ("N9 systems motivation + 2x2 linear algebra", 3), ("N10 eigenproblem, solving systems", 3), ("N11 phase plane", 2),
    ("N12 nonlinear systems", 3), ("notes_12_r01 numerics B", 1), ("N13 applications", 2),
]
# Candidate plans: segment boundaries as the number of TOPICS in each exam segment, and flex days per segment
PLANS = {
    "A (even blocks)":   dict(topic_counts=[4, 4, 4, 5], flex=[0, 1, 1, 1]),
    "B (E3 before W)":   dict(topic_counts=[4, 4, 3, 6], flex=[0, 1, 1, 1]),
}

def class_days():
    out, d = [], FIRST
    while d <= LAST:
        if d.weekday() in MEETS and not any(a <= d <= b for a, b in NO_CLASS):
            out.append(d)
        d += dt.timedelta(1)
    return out

def run():
    days = class_days()
    print(f"{len(days)} class days; content days planned: {sum(n for _, n in TOPICS)}\n")
    for name, p in PLANS.items():
        assert sum(p["topic_counts"]) == len(TOPICS), f"{name}: topic_counts must sum to {len(TOPICS)}"
        i, k, exams = 0, 0, []
        print(f"== Plan {name}")
        for seg, (cnt, fl) in enumerate(zip(p["topic_counts"], p["flex"]), 1):
            seg_topics = TOPICS[k:k + cnt]; k += cnt
            c = sum(n for _, n in seg_topics)
            start = days[i]
            i += c + fl
            rev, ex = days[i], days[i + 1]; i += 2
            exams.append(ex)
            print(f" Exam {seg}: {ex:%a %b %d}  (review {rev:%a %b %d}); {c} content days + {fl} flex; starts {start:%b %d}")
            print("   covers: " + "; ".join(n for n, _ in seg_topics))
        left = len(days) - i
        print(f" gaps between exams (calendar days): {[ (exams[j+1]-exams[j]).days for j in range(3)]}; class days after Exam 4: {left}")
        print(f" exams graded before W deadline ({WITHDRAW:%b %d}): {sum(e < WITHDRAW for e in exams)}; before mid-semester grades ({MIDSEM_GRADES:%b %d}): {sum(e < MIDSEM_GRADES for e in exams)}")
        print(f" Exam 4 on/before {LAST_EXAM_OK:%b %d}: {exams[-1] <= LAST_EXAM_OK}")
        bad = [e for e in exams if e in (dt.date(2027,3,8), dt.date(2027,3,30), dt.date(2027,2,26), dt.date(2027,3,24))]
        print(f" exams adjacent to a break (Feb 26, Mar 8, Mar 24, Mar 30): {[f'{e:%b %d}' for e in bad] or 'none'}\n")

run()
