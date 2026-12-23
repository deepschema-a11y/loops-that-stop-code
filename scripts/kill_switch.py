"""kill_switch.py - checked by the runner between attempts."""
import pathlib

def stop_requested(root="."):
    return pathlib.Path(root, "STOP_AGENT").exists()

if __name__ == "__main__":
    print("stop" if stop_requested() else "continue")
