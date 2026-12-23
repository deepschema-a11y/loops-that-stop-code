"""plan_check.py - does a plan file name files, checks and open questions?"""
import re
import sys

def gaps(text):
    wanted = {"files": r"(?im)^#+\s*files", "checks": r"(?im)^#+\s*checks",
              "questions": r"(?im)^#+\s*open questions"}
    return [k for k, p in wanted.items() if not re.search(p, text)]

if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as f:
        missing = gaps(f.read())
    print("missing: " + ", ".join(missing) if missing else "plan has all sections")
    sys.exit(1 if missing else 0)
