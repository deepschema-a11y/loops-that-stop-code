"""pair_loop.py - writer and reviewer with a bounded number of rounds."""
def pair(write, review, goal, rounds=2):
    notes = []
    for n in range(1, rounds + 1):
        diff = write(goal, notes)
        notes = review(goal, diff)
        if not notes:
            return "ready for person", n
    return "person must judge open findings", rounds

if __name__ == "__main__":
    answers = iter([["special case for test input"], []])
    print(pair(lambda g, n: "diff", lambda g, d: next(answers), "goal"))
