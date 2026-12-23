"""literal_leak.py - test literals that appear in newly added source lines."""
import re

def leaked(test_source, added_lines, min_len=5):
    literals = set(re.findall(r"['\"]([^'\"]{%d,})['\"]" % min_len, test_source))
    return sorted(l for l in literals if any(l in line for line in added_lines))

if __name__ == "__main__":
    print(leaked('book("BK-48213")', ['if booking_id == "BK-48213":']))
