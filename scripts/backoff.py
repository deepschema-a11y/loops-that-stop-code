"""backoff.py - waits for transient errors, with jitter and a ceiling."""
import random

def waits(tries=5, base=2.0, cap=60.0, rng=random.random):
    return [min(cap, base * 2 ** i) * (0.5 + rng() / 2) for i in range(tries)]

if __name__ == "__main__":
    print([round(w, 1) for w in waits(rng=lambda: 1.0)])
