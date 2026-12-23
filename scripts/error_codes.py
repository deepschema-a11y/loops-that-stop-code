"""error_codes.py - error codes used in a source tree, to compare before and after."""
import pathlib
import re

def codes(root):
    found = set()
    for p in pathlib.Path(root).rglob("*.py"):
        found |= set(re.findall(r"code=['\"]([A-Z_]+)['\"]", p.read_text(encoding="utf-8")))
    return sorted(found)

if __name__ == "__main__":
    print(codes("."))
