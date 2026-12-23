"""redact.py - mask common secret shapes before a log is stored."""
import re
import sys

SHAPES = re.compile(r"(sk-[A-Za-z0-9_-]{16,}|ghp_[A-Za-z0-9]{30,}|AKIA[0-9A-Z]{16})")

def redact(text):
    return SHAPES.sub("[REDACTED]", text)

if __name__ == "__main__":
    sys.stdout.write(redact(sys.stdin.read()))
