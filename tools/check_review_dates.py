"""Continuous freshness audit of the knowledge base.

Reads the YAML front matter of every ``docs/**/*.md`` file, compares ``review_date``
with today and prints the list of overdue pages.  ``--write`` also refreshes the
table on ``docs/ops/freshness.md``.  ``--strict`` exits with code 1 when overdue
pages exist (used for a hard gate; the CI uses the soft mode and only reports).

Usage:  python tools/check_review_dates.py [--write] [--strict] [--today YYYY-MM-DD]
"""
import argparse
import datetime as dt
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
PAGE = DOCS / "ops" / "freshness.md"
START, END = "<!-- freshness:start -->", "<!-- freshness:end -->"
REQUIRED = ("owner", "status", "review_date")


def front_matter(path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return None
    return yaml.safe_load(text.split("---", 2)[1]) or {}


def audit(today):
    rows, problems = [], []
    for path in sorted(DOCS.rglob("*.md")):
        if "reference" in path.parts:
            continue
        rel = path.relative_to(DOCS).as_posix()
        meta = front_matter(path)
        if meta is None or any(k not in meta for k in REQUIRED):
            problems.append(f"{rel}: front matter missing {REQUIRED}")
            continue
        review = meta["review_date"]
        review = review if isinstance(review, dt.date) else dt.date.fromisoformat(str(review))
        days = (review - today).days
        if meta["status"] == "deprecated":
            state = "DEPRECATED"
        elif days < 0:
            state = "OVERDUE"
        elif days <= 14:
            state = "DUE SOON"
        else:
            state = "OK"
        rows.append((rel, meta["owner"], meta["status"], review.isoformat(), days, state))
    return rows, problems


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--strict", action="store_true")
    parser.add_argument("--today", default=dt.date.today().isoformat())
    args = parser.parse_args()
    today = dt.date.fromisoformat(args.today)
    rows, problems = audit(today)

    print(f"Freshness audit {today}  ({len(rows)} documents)")
    print(f"{'STATE':11} {'DAYS':>5}  {'REVIEW':10}  {'STATUS':10} PAGE")
    for rel, _owner, status, review, days, state in rows:
        print(f"{state:11} {days:5d}  {review}  {status:10} {rel}")
    overdue = [r for r in rows if r[5] == "OVERDUE"]
    for p in problems:
        print("MISSING FRONT MATTER:", p)
    print(f"SUMMARY: overdue={len(overdue)} deprecated={sum(r[5] == 'DEPRECATED' for r in rows)} "
          f"missing_front_matter={len(problems)}")

    if args.write:
        table = ["| Сторінка | Власник | Статус | review_date | Днів | Стан |", "|---|---|---|---|---|---|"]
        table += [f"| `{r[0]}` | {r[1]} | {r[2]} | {r[3]} | {r[4]} | {r[5]} |" for r in rows]
        text = PAGE.read_text(encoding="utf-8")
        head, rest = text.split(START, 1)
        tail = rest.split(END, 1)[1]
        body = f"\n_Згенеровано {today}._\n\n" + "\n".join(table) + "\n"
        PAGE.write_text(head + START + body + END + tail, encoding="utf-8")
    if problems or (args.strict and overdue):
        sys.exit(1)


if __name__ == "__main__":
    main()
