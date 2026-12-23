"""trim.py - keep the head and the tail of long command output."""
import sys

def trim(text, head=20, tail=60):
    lines = text.splitlines()
    if len(lines) <= head + tail:
        return text
    cut = len(lines) - head - tail
    return "\n".join(lines[:head] + [f"... {cut} lines cut ..."] + lines[-tail:])

if __name__ == "__main__":
    sys.stdout.write(trim(sys.stdin.read()))
