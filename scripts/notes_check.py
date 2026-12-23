"""notes_check.py - paths mentioned in an instruction file that do not exist."""
import os
import re
import sys

def missing(text, root="."):
    paths = set(re.findall(r"\b[\w.-]+/[\w./-]*", text))
    return sorted(p for p in paths
                  if not os.path.exists(os.path.join(root, p.rstrip("."))))

if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as f:
        print(missing(f.read()))
