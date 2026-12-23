"""trend.py - merged share by month from the run log."""
from collections import defaultdict

def monthly(rows):
    total, merged = defaultdict(int), defaultdict(int)
    for r in rows:
        month = r["date"][:7]
        total[month] += 1
        merged[month] += r["outcome"] == "merged"
    return {m: round(merged[m] / total[m], 2) for m in sorted(total)}

if __name__ == "__main__":
    print(monthly([{"date": "2026-07-02", "outcome": "merged"},
                   {"date": "2026-07-09", "outcome": "abandoned"},
                   {"date": "2026-12-01", "outcome": "merged"}]))
