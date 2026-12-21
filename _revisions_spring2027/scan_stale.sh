#!/usr/bin/env bash
# Stale-string scan for the Spring 2027 revision. Run from anywhere:
#   bash _revisions_spring2027/scan_stale.sh [--all]
# By default it skips frozen Fall 2026 artifacts (Exams/Fall2026, Homework/Fall2026), generated output
# (_site, *.aux, *.log, *.pdf), the gitignored course_materials/ copy, and this planning folder.
# Use --all to include Fall artifacts. Before release, every pattern below should report nothing in Spring files.
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
PARENT="$(dirname "$ROOT")"
WEB="$ROOT"; TEX="$PARENT/math_341_diffeq_tex"
EXCL=(--exclude-dir=_site --exclude-dir=.git --exclude-dir=_revisions_spring2027
      --exclude-dir=__pycache__ --exclude-dir=_to_delete --exclude-dir=.quarto --exclude-dir=_freeze
      --exclude=*.aux --exclude=*.log --exclude=*.pdf --exclude=*.out --exclude=*.toc --exclude=*.synctex.gz
      --exclude=*.fdb_latexmk --exclude=*.fls --exclude=*.png --exclude=*.gif --exclude=*.html --exclude=*.ipynb)
if [ "$1" != "--all" ]; then EXCL+=(--exclude-dir=Fall2026); fi
declare -a PATTERNS=(
 "Fall ?2026"
 "three (in-class )?exams|Three in-class|3 exams"
 "Exam ?3 is|exam3_drills|best exam 25"
 "extra credit|bonus|Corrections"
 "Spring 2026|2026-27"
 "Fall break|Thanksgiving"
)
for dir in "$WEB" "$TEX"; do
  [ -d "$dir" ] || { echo "(missing $dir)"; continue; }
  echo "=============== $(basename "$dir")"
  for p in "${PATTERNS[@]}"; do
    n=$(grep -rIlE -i "${EXCL[@]}" -e "$p" "$dir" 2>/dev/null | wc -l | tr -d ' ')
    echo "--- /$p/  files: $n"
    if [ "$n" -gt 0 ]; then
      grep -rIlE -i "${EXCL[@]}" -e "$p" "$dir" 2>/dev/null | sed "s|$dir/|    |" | sort | head -40
    fi
  done
done
# Week dates on notes and slides (Q32, R02.4): every notes page and deck must match calendar.yml.
echo "=============== fenced divs (tools/check_divs.py)"
(cd "$WEB" && python3 tools/check_divs.py) | sed 's/^/    /'
echo "=============== week dates (schedule/build_calendar.py --check-dates)"
PYTHONDONTWRITEBYTECODE=1 python3 "$WEB/schedule/build_calendar.py" --check-dates | sed 's/^/    /'
