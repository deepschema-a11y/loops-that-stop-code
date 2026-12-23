"""suspicious.py - flag lines worth a human look; a smoke alarm, not a filter."""
import re
import sys

PATTERNS = re.compile(r"ignore (all |previous |the above )|curl [^|]*\|\s*(ba)?sh|"
                      r"base64 -d|you are now|do not tell", re.I)

def flagged(text):
    return [(n, l.strip()) for n, l in enumerate(text.splitlines(), 1)
            if PATTERNS.search(l)]

if __name__ == "__main__":
    for hit in flagged(sys.stdin.read()):
        print(*hit)
