"""lock.py - allow only one scheduled run at a time (Linux and macOS)."""
import fcntl
import sys

def acquire(path):
    handle = open(path, "w")
    try:
        fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        handle.close()
        return None
    return handle

if __name__ == "__main__":
    lock = acquire("agent-run.lock")
    if not lock:
        sys.exit("another run is active")
    print("lock held")
