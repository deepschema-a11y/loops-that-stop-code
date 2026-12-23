"""eval_set.py - pass rate on a fixed set of tasks, before and after a change."""
def pass_rate(results):
    return sum(results.values()) / len(results) if results else 0.0

def regressions(before, after):
    return sorted(t for t in before if before[t] and not after.get(t))

if __name__ == "__main__":
    a = {"fare": True, "refund": False, "receipt": True}
    b = {"fare": True, "refund": True, "receipt": False}
    print(pass_rate(a), pass_rate(b), regressions(a, b))
