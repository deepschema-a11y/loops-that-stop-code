"""task_prompt.py - build a task prompt from a goal sheet."""
def prompt(sheet):
    order = ["outcome", "check", "keep", "scope", "start_at", "if_stuck"]
    missing = [k for k in ("outcome", "check", "if_stuck") if not sheet.get(k)]
    if missing:
        raise ValueError("goal sheet missing: " + ", ".join(missing))
    return "\n".join(f"{k.replace('_', ' ').title()}: {sheet[k]}"
                     for k in order if sheet.get(k))

if __name__ == "__main__":
    print(prompt({"outcome": "zero seats returns 422", "check": "pytest tests/booking",
                  "if_stuck": "report STATUS: blocked"}))
