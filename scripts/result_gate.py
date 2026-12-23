"""result_gate.py - fail the job when the agent's JSON result reports an error."""
import json
import sys

def verdict(raw):
    try:
        data = json.loads(raw)
    except ValueError:
        return 2, "no readable result"
    if data.get("is_error"):
        return 1, str(data.get("subtype", "error"))
    return 0, "completed"

if __name__ == "__main__":
    code, message = verdict(sys.stdin.read())
    print(message)
    sys.exit(code)
