"""console_gate.py - fail on browser console errors saved by a test run."""
import json
import sys

IGNORE = ("favicon",)

def errors(entries):
    return [e["text"] for e in entries
            if e.get("type") == "error" and not any(i in e["text"] for i in IGNORE)]

if __name__ == "__main__":
    data = json.loads(sys.stdin.read() or "[]")
    found = errors(data)
    print("\n".join(found) or "no console errors")
    sys.exit(1 if found else 0)
