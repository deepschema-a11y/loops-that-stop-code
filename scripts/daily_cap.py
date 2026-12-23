"""daily_cap.py - refuse to start a run if today's spend is at the cap."""
import csv
import datetime
import sys

def spent_today(rows, today):
    return sum(float(r["usd"]) for r in rows if r["date"] == today)

def may_start(rows, cap, run_cap, today):
    return spent_today(rows, today) + run_cap <= cap

if __name__ == "__main__":
    today = datetime.date.today().isoformat()
    rows = [{"date": today, "usd": "18.5"}]
    ok = may_start(rows, cap=20.0, run_cap=3.0, today=today)
    print("start" if ok else "refused: daily cap")
