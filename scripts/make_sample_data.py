"""make_sample_data.py - write an invented run log as CSV."""
import csv
import datetime
import random

def rows(n=60, seed=3):
    r = random.Random(seed)
    start = datetime.date(2026, 10, 1)
    for i in range(n):
        ending = r.choices(["done", "blocked", "exhausted"], [7, 2, 1])[0]
        outcome = r.choice(["merged", "merged", "reworked"]) if ending == "done" else "abandoned"
        yield {"date": (start + datetime.timedelta(days=i)).isoformat(),
               "turns": r.randint(4, 30), "usd": round(r.uniform(0.2, 2.5), 2),
               "ending": ending, "outcome": outcome}

if __name__ == "__main__":
    data = list(rows())
    with open("sample_runs.csv", "w", newline="") as f:
        w = csv.DictWriter(f, list(data[0]))
        w.writeheader()
        w.writerows(data)
    print(f"wrote {len(data)} invented runs to sample_runs.csv")
