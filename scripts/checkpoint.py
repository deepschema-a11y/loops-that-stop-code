"""checkpoint.py - commit only when the check passes."""
import subprocess

def checkpoint(message, check, execute=subprocess.run):
    if execute(check).returncode != 0:
        return False
    execute(["git", "add", "-A"])
    execute(["git", "commit", "-m", message])
    return True

if __name__ == "__main__":
    fake = lambda cmd: type("R", (), {"returncode": 0})()
    print(checkpoint("green", ["make", "check"], execute=fake))
