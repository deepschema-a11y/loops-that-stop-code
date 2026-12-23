"""retire.py - flag loops with low merge rates or overdue reviews."""
import datetime

def flags(loop, today):
    out = []
    if loop["runs"] and loop["merged"] / loop["runs"] < 0.3:
        out.append("low merge rate")
    if datetime.date.fromisoformat(loop["review_by"]) < today:
        out.append("review overdue")
    return out

if __name__ == "__main__":
    print(flags({"runs": 40, "merged": 6, "review_by": "2026-09-30"},
                datetime.date(2026, 12, 23)))
