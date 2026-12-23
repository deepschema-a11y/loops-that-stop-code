"""test_sold_out.py - written by a person before the agent starts."""
def book(sailing, seats):
    if seats > sailing["free"]:
        return 409
    sailing["free"] -= seats
    return 201

def test_sold_out_sailing_is_refused():
    sailing = {"free": 1}
    assert book(sailing, 2) == 409
    assert sailing["free"] == 1

def test_last_seat_can_be_booked():
    assert book({"free": 1}, 1) == 201

if __name__ == "__main__":
    test_sold_out_sailing_is_refused()
    test_last_seat_can_be_booked()
    print("ok")
