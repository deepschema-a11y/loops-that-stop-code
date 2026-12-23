"""test_edits.py - flag changes that weaken tests, from a unified diff."""
import re
import sys

WEAKEN = re.compile(r"^\+.*(\.skip\b|@pytest\.mark\.(skip|xfail)|assert True\b|\.only\()")

def flags(diff):
    out, path = [], ""
    for line in diff.splitlines():
        if line.startswith("+++ "):
            path = line[4:].removeprefix("b/")
        elif "test" in path:
            if WEAKEN.search(line):
                out.append((path, "skip or trivial assert added", line[1:].strip()))
            elif re.match(r"^-\s*assert\b", line):
                out.append((path, "assertion removed", line[1:].strip()))
    return out

if __name__ == "__main__":
    for f in flags(sys.stdin.read()):
        print(*f, sep=": ")
