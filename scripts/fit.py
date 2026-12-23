"""fit.py - a quick screen before starting an unattended run."""
def fit(has_check, reversible, clear_done, needs_judgement):
    if not reversible:
        return "do not run unattended"
    if not (has_check and clear_done):
        return "work interactively first"
    return "loop with review" if needs_judgement else "loop"

if __name__ == "__main__":
    print(fit(True, True, True, False))
    print(fit(False, True, True, False))
