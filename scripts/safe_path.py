"""safe_path.py - a path check and the tests that try to break it."""
import os

def resolve(base, name):
    target = os.path.realpath(os.path.join(base, name))
    root = os.path.realpath(base)
    if os.path.commonpath([root, target]) != root:
        raise ValueError("outside base")
    return target

if __name__ == "__main__":
    for name in ("ticket.pdf", "../secret", "/etc/passwd"):
        try:
            print("ok   ", resolve("/srv/tickets", name))
        except ValueError:
            print("block", name)
