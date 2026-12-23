"""integrity.py - hash guard files before a run and compare afterwards."""
import hashlib
import pathlib

def snapshot(paths):
    return {p: hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
            if pathlib.Path(p).is_file() else None for p in paths}

def changed(before, after):
    return sorted(p for p in before if before[p] != after.get(p))

if __name__ == "__main__":
    guard = ["Makefile", ".claude/settings.json"]
    print(changed(snapshot(guard), snapshot(guard)))
