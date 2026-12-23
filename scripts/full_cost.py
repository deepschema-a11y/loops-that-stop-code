"""full_cost.py - tokens plus human time for one kind of task."""
def full_cost(usd_tokens, review_min, rework_min, hourly=80.0):
    return usd_tokens + (review_min + rework_min) / 60 * hourly

if __name__ == "__main__":
    print(round(full_cost(1.20, 20, 15), 2))
