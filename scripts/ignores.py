"""ignores.py - count suppressions added by a change."""
import re
import sys

SUPPRESS = re.compile(r"^\+.*(# type: ignore|cast\(Any|: Any\b|# noqa)")

def added_suppressions(diff):
    return [l[1:].strip() for l in diff.splitlines()
            if SUPPRESS.search(l) and not l.startswith("+++")]

if __name__ == "__main__":
    print(added_suppressions(sys.stdin.read()))
