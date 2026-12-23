"""repro_check.py - a reproduction counts only if it fails on the old code."""
def valid_reproduction(run_on_old, run_on_fix):
    if run_on_old():
        return "not a reproduction: passes before the fix"
    return "good" if run_on_fix() else "fix incomplete"

if __name__ == "__main__":
    print(valid_reproduction(lambda: False, lambda: True))
    print(valid_reproduction(lambda: True, lambda: True))
