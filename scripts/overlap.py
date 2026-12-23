"""overlap.py - refuse a split in which two workers may touch one file."""
from itertools import combinations

def overlaps(plan):
    return {(a, b): sorted(set(plan[a]) & set(plan[b]))
            for a, b in combinations(plan, 2) if set(plan[a]) & set(plan[b])}

if __name__ == "__main__":
    print(overlaps({"w1": ["fare.py", "db.py"], "w2": ["refund.py", "db.py"]}))
