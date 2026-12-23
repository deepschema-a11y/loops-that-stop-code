"""per_task.py - cost per successful task, counting failed runs."""
def per_success(runs):
    total = sum(r["usd"] for r in runs)
    done = sum(r["ending"] == "done" for r in runs)
    return total / done if done else float("inf")

if __name__ == "__main__":
    small = [{"usd": 0.3, "ending": "done"}, {"usd": 0.4, "ending": "exhausted"},
             {"usd": 0.4, "ending": "exhausted"}]
    large = [{"usd": 0.7, "ending": "done"}, {"usd": 0.6, "ending": "done"}]
    print(round(per_success(small), 2), round(per_success(large), 2))
