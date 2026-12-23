"""flaky.py - run a test command repeatedly and count failures."""
import subprocess
import sys

def rate(cmd, runs=10, execute=subprocess.run):
    failed = sum(execute(cmd, capture_output=True).returncode != 0 for _ in range(runs))
    return failed / runs

if __name__ == "__main__":
    r = rate(sys.argv[1:])
    print(f"failed {r:.0%} of runs")
    sys.exit(1 if 0 < r < 1 else 0)
