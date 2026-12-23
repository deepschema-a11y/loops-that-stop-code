"""new_deps.py - names added to requirements.txt between two versions."""
import re

def names(text):
    return {re.split(r"[\[<>=!~; ]", l.strip())[0].lower()
            for l in text.splitlines() if l.strip() and not l.startswith(("#", "-"))}

def added(before, after):
    return sorted(names(after) - names(before))

if __name__ == "__main__":
    print(added("flask==3.0\n", "flask==3.0\nrequestz>=1\n"))
