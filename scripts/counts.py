"""counts.py - compare pytest summary lines from before and after a run."""
import re

def counts(summary):
    return {word: int(n) for n, word in
            re.findall(r"(\d+) (passed|failed|skipped|xfailed|deselected)", summary)}

def weaker(before, after):
    a, b = counts(before), counts(after)
    out = []
    if b.get("passed", 0) < a.get("passed", 0):
        out.append("fewer tests pass")
    for k in ("skipped", "xfailed", "deselected"):
        if b.get(k, 0) > a.get(k, 0):
            out.append(f"more {k}")
    return out

if __name__ == "__main__":
    print(weaker("212 passed, 1 skipped", "209 passed, 4 skipped"))
