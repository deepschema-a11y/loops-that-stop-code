"""report.py - parse the status block an agent was asked to end with."""
import re

FIELDS = ("STATUS", "TRIED", "EVIDENCE", "NEEDED")

def parse(text):
    out = {}
    for name in FIELDS:
        m = re.search(rf"(?m)^{name}:\s*(.+)$", text)
        if m:
            out[name.lower()] = m.group(1).strip()
    return out

if __name__ == "__main__":
    print(parse("notes\nSTATUS: blocked\nNEEDED: sandbox card number\n"))
