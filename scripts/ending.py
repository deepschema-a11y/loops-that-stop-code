"""ending.py - decide the ending from facts, never from the agent's summary."""
def ending(checks_passed, limit_hit, needs_person, violation):
    if violation:
        return "aborted"
    if checks_passed:
        return "done"
    if needs_person:
        return "blocked"
    return "exhausted" if limit_hit else "unfinished"

if __name__ == "__main__":
    print(ending(False, True, False, False))
    print(ending(True, True, False, False))
