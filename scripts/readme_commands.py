"""readme_commands.py - pull shell commands out of a Markdown file."""
import re
import sys

def commands(text):
    blocks = re.findall(r"```(?:bash|sh)\n(.*?)```", text, re.S)
    return [l.strip() for b in blocks for l in b.splitlines()
            if l.strip() and not l.lstrip().startswith("#")]

if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as f:
        print("\n".join(commands(f.read())))
