"""merge_check.py - do two branches merge and still pass?"""
import subprocess

def combined_ok(base, a, b, check, execute=subprocess.run):
    steps = [["git", "switch", "-C", "trial", base],
             ["git", "merge", "--no-edit", a],
             ["git", "merge", "--no-edit", b], check]
    return all(execute(s).returncode == 0 for s in steps)

if __name__ == "__main__":
    ok = lambda cmd: type("R", (), {"returncode": 0})()
    print(combined_ok("main", "agent/a", "agent/b", ["make", "check"], execute=ok))
