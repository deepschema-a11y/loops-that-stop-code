"""run_record.py - one JSON line per run."""
import datetime
import json

def record(path, **fields):
    fields["at"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
    with open(path, "a", encoding="utf-8") as f:
        f.write(json.dumps(fields, sort_keys=True) + "\n")

if __name__ == "__main__":
    record("runs.jsonl", task="refunds", ending="blocked", usd=0.42)
    print(open("runs.jsonl").read().strip())
