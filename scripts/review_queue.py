"""review_queue.py - age of open agent pull requests."""
import datetime

def stale(prs, today, days=3):
    return [p["id"] for p in prs
            if (today - datetime.date.fromisoformat(p["opened"])).days > days]

if __name__ == "__main__":
    prs = [{"id": 41, "opened": "2026-12-01"}, {"id": 44, "opened": "2026-12-09"}]
    print(stale(prs, datetime.date(2026, 12, 10)))
