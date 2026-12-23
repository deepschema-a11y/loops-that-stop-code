"""runner.py - drive a headless agent against a check command."""
import json
import subprocess
import sys

def agent_cmd(prompt, turns=15, usd=2.0):
    return ["claude", "-p", prompt, "--max-turns", str(turns),
            "--max-budget-usd", str(usd), "--permission-mode", "acceptEdits",
            "--output-format", "json"]

def run(task, check, tries=3, execute=subprocess.run):
    prompt, spent = task, 0.0
    for attempt in range(1, tries + 1):
        out = execute(agent_cmd(prompt), capture_output=True, text=True).stdout
        try:
            spent += float(json.loads(out).get("total_cost_usd", 0))
        except ValueError:
            pass
        result = execute(check, capture_output=True, text=True)
        if result.returncode == 0:
            return {"ending": "done", "attempts": attempt, "usd": spent}
        tail = (result.stdout + result.stderr)[-3000:]
        prompt = f"{task}\n\nThe check still fails:\n{tail}"
    return {"ending": "exhausted", "attempts": tries, "usd": spent}

if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit("usage: runner.py 'task' check-command ...")
    print(run(sys.argv[1], sys.argv[2:]))
