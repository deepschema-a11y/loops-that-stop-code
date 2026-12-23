"""turn_limit.py - suggest a turn limit from past successful runs."""
import math
import statistics

def suggest(turns, factor=2.0, floor=8):
    if not turns:
        return floor
    return max(floor, math.ceil(statistics.median(turns) * factor))

if __name__ == "__main__":
    print(suggest([6, 9, 7, 11, 30, 8]))
