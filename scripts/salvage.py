"""salvage.py - save a run's work as a patch before discarding the branch."""
import datetime
import subprocess

def salvage(label, execute=subprocess.run):
    name = f"{datetime.date.today():%Y%m%d}-{label}.patch"
    diff = execute(["git", "diff", "HEAD"], capture_output=True, text=True).stdout
    with open(name, "w", encoding="utf-8") as f:
        f.write(diff)
    return name

if __name__ == "__main__":
    fake = lambda *a, **k: type("R", (), {"stdout": "diff text\n"})()
    print(salvage("refunds", execute=fake))
