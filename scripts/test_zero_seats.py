"""test_zero_seats.py - the acceptance test written before the run."""
def validate(seats):
    return 201 if isinstance(seats, int) and seats >= 1 else 422

def test_rejects_zero_negative_and_non_numbers():
    for bad in (0, -3, "2", None):
        assert validate(bad) == 422

def test_accepts_one():
    assert validate(1) == 201

if __name__ == "__main__":
    test_rejects_zero_negative_and_non_numbers()
    test_accepts_one()
    print("ok")
