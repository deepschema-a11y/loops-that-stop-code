"""properties.py - rules that hold for any input, checked with random cases."""
import random

def fare_cents(base, passengers, child=0):
    return base * passengers - (base // 2) * child

def check(fare, cases=500, seed=1):
    r = random.Random(seed)
    for _ in range(cases):
        base, adults, child = r.randint(100, 9000), r.randint(0, 9), r.randint(0, 9)
        total = adults + child
        value = fare(base, total, child)
        assert value >= 0, ("negative", base, total, child)
        assert value <= base * total, ("over full price", base, total, child)

if __name__ == "__main__":
    check(fare_cents)
    print("properties hold")
