"""triage.py - group failures by message so the report is short."""
import re
from collections import Counter

def group(lines):
    norm = (re.sub(r"\d+", "N", l.split("FAILED", 1)[1].strip())
            for l in lines if "FAILED" in l)
    return Counter(norm).most_common()

if __name__ == "__main__":
    print(group(["FAILED a::t1 - timeout 30", "FAILED a::t1 - timeout 45", "ok"]))
