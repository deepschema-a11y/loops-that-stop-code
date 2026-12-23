"""keep_if_better.py - keep a change only when the metric improves enough."""
def decide(before_ms, after_ms, tests_pass, margin=0.05):
    if not tests_pass:
        return "revert: tests fail"
    if after_ms > before_ms * (1 - margin):
        return "revert: no real gain"
    return "keep"

if __name__ == "__main__":
    print(decide(900, 870, True))
    print(decide(900, 410, True))
