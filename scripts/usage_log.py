"""usage_log.py - append one run's JSON result to a CSV."""
import csv
import datetime
import json
import os
import sys

FIELDS = ["date", "task", "turns", "usd", "session"]

def row(task, result):
    return {"date": datetime.date.today().isoformat(), "task": task,
            "turns": result.get("num_turns", ""),
            "usd": result.get("total_cost_usd", ""),
            "session": result.get("session_id", "")}

if __name__ == "__main__":
    data = json.loads(sys.stdin.read() or "{}")
    new = not os.path.exists("runs.csv")
    with open("runs.csv", "a", newline="") as f:
        w = csv.DictWriter(f, FIELDS)
        if new:
            w.writeheader()
        w.writerow(row(sys.argv[1] if len(sys.argv) > 1 else "unnamed", data))
