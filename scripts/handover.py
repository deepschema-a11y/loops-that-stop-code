"""handover.py - write the factual part of a handover from git and checks."""
import subprocess

def git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True).stdout.strip()

def handover(check_status, next_step):
    return "\n".join([f"COMMIT: {git('rev-parse', '--short', 'HEAD') or 'none'}",
                      f"UNCOMMITTED: {len(git('status', '--porcelain').splitlines())} files",
                      f"CHECKS: {check_status}",
                      f"NEXT: {next_step}"])

if __name__ == "__main__":
    print(handover("not run", "refund path"))
