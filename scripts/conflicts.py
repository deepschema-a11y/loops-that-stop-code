"""conflicts.py - a goal that protects a path it also asks to change."""
import fnmatch

def clashes(change, protect):
    return [(c, p) for c in change for p in protect
            if fnmatch.fnmatch(c, p) or fnmatch.fnmatch(p, c)]

if __name__ == "__main__":
    print(clashes(["tests/unit/test_fare.py"], ["tests/*"]))
