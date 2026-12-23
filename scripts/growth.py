"""growth.py - input tokens when each step resends the history."""
def total_input(steps, base=8000, added_per_step=2500):
    return sum(base + added_per_step * i for i in range(steps))

if __name__ == "__main__":
    for n in (10, 40, 160):
        print(f"{n:>4} steps  {total_input(n):>12,} tokens")
