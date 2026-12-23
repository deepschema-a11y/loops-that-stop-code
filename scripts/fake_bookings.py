"""fake_bookings.py - invented rows for a disposable test database."""
import random

def rows(n=20, seed=7):
    r = random.Random(seed)
    return [{"id": i, "sailing": r.choice(["07:00", "12:00", "18:00"]),
             "seats": r.randint(1, 5), "email": f"rider{i}@example.com"}
            for i in range(1, n + 1)]

if __name__ == "__main__":
    for row in rows(3):
        print(row)
