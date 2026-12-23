"""limits.py - one object that knows when a run must end."""
import time

class Limits:
    def __init__(self, steps=30, seconds=1800, usd=5.0, repeats=3):
        self.max = dict(steps=steps, seconds=seconds, usd=usd, repeats=repeats)
        self.steps, self.usd, self.seen, self.start = 0, 0.0, {}, time.monotonic()

    def record(self, cost, error=""):
        self.steps += 1
        self.usd += cost
        if error:
            self.seen[error] = self.seen.get(error, 0) + 1

    def reason(self):
        if self.steps >= self.max["steps"]:
            return "steps"
        if self.usd >= self.max["usd"]:
            return "money"
        if time.monotonic() - self.start >= self.max["seconds"]:
            return "time"
        if self.seen and max(self.seen.values()) >= self.max["repeats"]:
            return "repeated failure"
        return None

if __name__ == "__main__":
    lim = Limits()
    for _ in range(3):
        lim.record(0.4, "card declined")
    print(lim.reason())
