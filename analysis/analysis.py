"""Refresh the README from the canonical CSV. Run: python analysis/analysis.py --write-readme (text-only legacy dashboard)"""
import csv
from datetime import date, timedelta
from pathlib import Path
from statistics import mean, median
import argparse

ROOT = Path(__file__).resolve().parent.parent

def parse(value):
    return date.fromisoformat(value) if value else None

def main():
    parser = argparse.ArgumentParser(description="Calculate cycle forecast; do not overwrite calendar dashboard by default.")
    parser.add_argument("--write-readme", action="store_true", help="Explicitly replace root README with legacy text-only dashboard")
    args = parser.parse_args()
    with (ROOT / "data/period_history.csv").open(newline="") as f:
        rows = list(csv.DictReader(f))
    records = sorted(
        [(parse(r["period_start"]), parse(r["period_end"]))
         for r in rows if r["period_start"]], key=lambda r: r[0])
    if not records:
        raise ValueError("No period start dates recorded")
    intervals = [(b[0] - a[0]).days for a, b in zip(records, records[1:])]
    # Exclude pregnancy/postpartum gap and ambiguous long gaps; do not impute.
    # Other gaps may be missing records or delayed starts, not missed periods.
    valid = [d for d in intervals if 21 <= d <= 45][-12:]
    durations = [(e - s).days + 1 for s, e in records if e][-12:]
    start, end = records[-1]
    with (ROOT / "data/mood_history.csv").open(newline="") as f:
        mood_rows = list(csv.DictReader(f))
    pms_days = sorted({parse(r["date"]) for r in mood_rows
                       if r["pms"].strip().lower() == "yes" and r["date"]
                       and parse(r["date"]).strftime("%Y-%m") == start.strftime("%Y-%m")})
    fmt = lambda d: d.strftime("%b %d, %Y")
    current = date.today()
    pred = start + timedelta(days=round(mean(valid))) if valid else None
    # Observed recent range, not a confidence interval.
    low = start + timedelta(days=min(valid)) if valid else None
    high = start + timedelta(days=max(valid)) if valid else None
    pred_end = pred + timedelta(days=round(median(durations))-1) if pred and durations else None
    pms_dates = "; ".join(fmt(d) for d in pms_days)
    last_cycle = intervals[-1] if intervals and 21 <= intervals[-1] <= 45 else None
    end_text = fmt(end) if end else "Not recorded"
    lines = [
        "# Period Tracker", "", f"Last updated: {fmt(current)}", "",
        f"## {start.strftime('%B %Y')} · Latest recorded cycle", "",
        "| Metric | Record |", "|---|---|",
        f"| Period start | {fmt(start)} |",
        f"| Period end | {end_text} |",
        f"| Cycle length | {str(last_cycle) + ' days' if last_cycle else 'Unknown'} |",
        f"| PMS dates | {pms_dates or 'Not recorded'} |", ""
    ]
    if pred:
        lines += [
            f"## {pred.strftime('%B %Y')} · Next cycle prediction", "",
            "| Metric | Estimate |", "|---|---|",
            f"| Period start | {fmt(pred)} |",
            f"| Period end | {fmt(pred_end) if pred_end else 'Unknown'} |",
            f"| Possible start window | {fmt(low)} – {fmt(high)} |",
            f"| PMS planning estimate | {fmt(pred - timedelta(days=5))} |", "",
            f"Based on {len(valid)} recent usable intervals (mean {mean(valid):.1f} days). "
            "The start window uses the observed recent range. PMS timing assumes five days before onset; "
            "insufficient dated PMS history for a reliable prediction. Estimates only, not contraception guidance.", ""
        ]
    report = "\n".join(lines)
    if args.write_readme:
        (ROOT / "README.md").write_text(report, encoding="utf-8")
    else:
        print(report)

if __name__ == "__main__":
    main()
