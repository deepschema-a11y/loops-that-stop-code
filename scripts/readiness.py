"""readiness.py - is a repository ready for unattended runs?"""
import os

def readiness(root=".", exists=os.path.exists):
    items = {"one check command": "Makefile", "agent notes": "CLAUDE.md",
             "ignore file": ".gitignore", "tests folder": "tests"}
    return {name: exists(os.path.join(root, p)) for name, p in items.items()}

if __name__ == "__main__":
    for name, ok in readiness().items():
        print("yes" if ok else "NO ", name)
