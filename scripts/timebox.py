"""timebox.py - run a command with a wall-clock limit and kill the whole group."""
import os
import signal
import subprocess
import sys

def run(cmd, seconds):
    proc = subprocess.Popen(cmd, start_new_session=True)
    try:
        return proc.wait(timeout=seconds)
    except subprocess.TimeoutExpired:
        os.killpg(proc.pid, signal.SIGKILL)
        proc.wait()
        return 124

if __name__ == "__main__":
    print(run([sys.executable, "-c", "import time; time.sleep(5)"], 1))
