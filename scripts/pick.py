"""pick.py - best passing attempt: fewest files, then fewest lines."""
def pick(attempts):
    passing = [a for a in attempts if a["passed"]]
    if not passing:
        return None
    return min(passing, key=lambda a: (a["files"], a["lines"]))["id"]

if __name__ == "__main__":
    print(pick([{"id": "a", "passed": True, "files": 4, "lines": 90},
                {"id": "b", "passed": True, "files": 2, "lines": 40},
                {"id": "c", "passed": False, "files": 1, "lines": 5}]))
