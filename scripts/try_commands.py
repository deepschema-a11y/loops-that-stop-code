"""try_commands.py - run claimed setup commands and report which work."""
import shlex
import subprocess

def try_all(commands, execute=subprocess.run, timeout=300):
    results = {}
    for c in commands:
        done = execute(shlex.split(c), capture_output=True, timeout=timeout)
        results[c] = done.returncode == 0
    return results

if __name__ == "__main__":
    print(try_all(["python3 --version"]))
