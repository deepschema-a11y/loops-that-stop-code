"""run_summary.py - totals by ending from a run log CSV."""
import csv
import sys
from collections import defaultdict

def by_ending(rows):
    out = defaultdict(lambda: [0, 0.0])
    for r in rows:
        out[r["ending"]][0] += 1
        out[r["ending"]][1] += float(r["usd"])
    return {k: (n, round(usd, 2)) for k, (n, usd) in out.items()}

if __name__ == "__main__":
    with open(sys.argv[1] if len(sys.argv) > 1 else "sample_runs.csv", newline="") as f:
        print(by_ending(csv.DictReader(f)))
