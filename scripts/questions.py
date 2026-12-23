"""questions.py - collect open questions from a run's final report."""
import re

def open_questions(report):
    return [m.strip() for m in re.findall(r"(?m)^QUESTION:\s*(.+)$", report)]

if __name__ == "__main__":
    print(open_questions("done\nQUESTION: should refunds round down?\n"))
