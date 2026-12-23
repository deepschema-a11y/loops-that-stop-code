"""gate.py - Stop hook: run checks, give up after a few failed tries."""
import json
import os
import subprocess
import sys
import tempfile

MAX_TRIES = 3

def bump(session):
    path = os.path.join(tempfile.gettempdir(), f"gate-{session}")
    try:
        with open(path) as f:
            n = int(f.read()) + 1
    except (OSError, ValueError):
        n = 1
    with open(path, "w") as f:
        f.write(str(n))
    return n

if __name__ == "__main__":
    event = json.load(sys.stdin)
    result = subprocess.run(["make", "check"], capture_output=True, text=True)
    if result.returncode != 0 and bump(event.get("session_id", "none")) <= MAX_TRIES:
        print((result.stdout + result.stderr)[-3000:], file=sys.stderr)
        sys.exit(2)
