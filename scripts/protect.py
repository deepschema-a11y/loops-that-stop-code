"""protect.py - PreToolUse hook: refuse edits under protected paths."""
import json
import sys

PROTECTED = ("tests/acceptance/", "migrations/", ".github/", ".claude/")

def blocked(path, root=""):
    rel = path[len(root):].lstrip("/") if root and path.startswith(root) else path
    return rel.startswith(PROTECTED)

if __name__ == "__main__":
    event = json.load(sys.stdin)
    target = event.get("tool_input", {}).get("file_path", "")
    if blocked(target, event.get("cwd", "")):
        print(f"{target} is protected. Report if it must change.", file=sys.stderr)
        sys.exit(2)
