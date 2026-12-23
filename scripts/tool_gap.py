"""tool_gap.py - which loop controls a tool lacks, from your own notes."""
CONTROLS = ["headless", "turn or token limit", "money limit", "permissions",
            "sandbox", "stop check", "structured output"]

def missing(has):
    return [c for c in CONTROLS if c not in has]

if __name__ == "__main__":
    print(missing({"headless", "sandbox", "permissions"}))
