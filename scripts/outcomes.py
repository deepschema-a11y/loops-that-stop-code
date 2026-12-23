"""outcomes.py - merged, reworked and abandoned agent changes."""
from collections import Counter

def summary(changes):
    c = Counter(x["outcome"] for x in changes)
    total = sum(c.values()) or 1
    return {k: f"{v / total:.0%}" for k, v in c.items()}

if __name__ == "__main__":
    print(summary([{"outcome": "merged"}] * 6 + [{"outcome": "reworked"}] * 3
                  + [{"outcome": "abandoned"}]))
