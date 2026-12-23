"""migrate.py - apply a change per file; keep it only if the check passes."""
import subprocess

def git(*args):
    subprocess.run(["git", *args], check=True)

def migrate(files, change, check, keep=None, revert=None):
    keep = keep or (lambda f: (git("add", f), git("commit", "-m", f"migrate {f}")))
    revert = revert or (lambda f: git("checkout", "--", f))
    done, failed = [], []
    for f in files:
        change(f)
        if check(f):
            keep(f)
            done.append(f)
        else:
            revert(f)
            failed.append(f)
    return done, failed

if __name__ == "__main__":
    print(migrate(["a.py", "b.py"], lambda f: None, lambda f: f == "a.py",
                  keep=lambda f: None, revert=lambda f: None))
