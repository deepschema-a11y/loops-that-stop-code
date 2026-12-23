"""ladder.py - run checks in order and stop at the first failure."""
import subprocess
import sys

CHECKS = [("format", ["ruff", "format", "--check", "."]),
          ("lint", ["ruff", "check", "."]),
          ("types", ["mypy", "src"]),
          ("tests", ["pytest", "-q"])]

def run(checks, execute=subprocess.run):
    for name, cmd in checks:
        result = execute(cmd, capture_output=True, text=True)
        if result.returncode != 0:
            return name, (result.stdout + result.stderr)[-4000:]
    return None, ""

if __name__ == "__main__":
    failed, output = run(CHECKS)
    if failed:
        print(f"{failed} failed:\n{output}", file=sys.stderr)
        sys.exit(2)
