"""plan_guard.py - flag deletes and replacements in a Terraform JSON plan."""
import json
import sys

def destructive(plan):
    return [c["address"] for c in plan.get("resource_changes", [])
            if "delete" in c.get("change", {}).get("actions", [])]

if __name__ == "__main__":
    found = destructive(json.loads(sys.stdin.read() or "{}"))
    print("\n".join(found) or "no deletions")
    sys.exit(1 if found else 0)
