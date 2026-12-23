"""stall.py - stop when the same failure keeps returning."""
import hashlib
import re

def fingerprint(output):
    text = re.sub(r"0x[0-9a-f]+|\d+(\.\d+)?s\b|line \d+|\d{4}-\d\d-\d\d[ T]\S+", "", output)
    return hashlib.sha256(text.strip().encode()).hexdigest()[:12]

def stalled(history, window=3):
    last = history[-window:]
    return len(last) == window and len(set(last)) == 1

if __name__ == "__main__":
    runs = ["Error at line 4 in 0.2s", "Error at line 9 in 0.4s", "Error at line 4 in 1s"]
    print(stalled([fingerprint(r) for r in runs]))
