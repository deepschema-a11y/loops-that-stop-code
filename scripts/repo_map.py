"""repo_map.py - a short map: folders with their Python file counts."""
import pathlib
from collections import Counter

def repo_map(root=".", depth=2, top=12):
    counts = Counter()
    for p in pathlib.Path(root).rglob("*.py"):
        parts = p.relative_to(root).parts[:-1]
        if not any(x.startswith(".") for x in parts):
            counts["/".join(parts[:depth]) or "."] += 1
    return counts.most_common(top)

if __name__ == "__main__":
    for folder, n in repo_map():
        print(f"{n:>5}  {folder}")
