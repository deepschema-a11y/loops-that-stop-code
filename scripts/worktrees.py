"""worktrees.py - one branch and folder per task."""
import re
import subprocess
import sys

def plan(task, base=".."):
    slug = re.sub(r"[^a-z0-9]+", "-", task.lower()).strip("-")[:40]
    return f"{base}/wt-{slug}", f"agent/{slug}"

if __name__ == "__main__":
    for task in sys.argv[1:]:
        path, branch = plan(task)
        subprocess.run(["git", "worktree", "add", path, "-b", branch], check=True)
