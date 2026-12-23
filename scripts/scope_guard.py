"""scope_guard.py - changed files that fall outside the agreed paths."""
import fnmatch
import subprocess
import sys

def outside(changed, allowed):
    return [p for p in changed if not any(fnmatch.fnmatch(p, a) for a in allowed)]

def changed_files():
    out = subprocess.run(["git", "status", "--porcelain"], capture_output=True,
                         text=True, check=True).stdout
    return [line[3:] for line in out.splitlines()]

if __name__ == "__main__":
    extra = outside(changed_files(), sys.argv[1:])
    if extra:
        print("outside scope: " + ", ".join(extra), file=sys.stderr)
        sys.exit(2)
