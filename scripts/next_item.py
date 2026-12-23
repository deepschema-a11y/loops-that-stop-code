"""next_item.py - take the first unchecked box from a task file."""
import re

def next_item(text):
    m = re.search(r"(?m)^- \[ \] (.+)$", text)
    return m.group(1) if m else None

def tick(text, item):
    return text.replace(f"- [ ] {item}", f"- [x] {item}", 1)

if __name__ == "__main__":
    tasks = "- [x] fares\n- [ ] refunds\n- [ ] receipts\n"
    item = next_item(tasks)
    print(item, "|", next_item(tick(tasks, item)))
