"""bump_kind.py - classify a version change to decide how much review."""
def kind(old, new):
    a = [int(x) for x in old.split(".")[:3]]
    b = [int(x) for x in new.split(".")[:3]]
    for label, x, y in zip(("major", "minor", "patch"), a, b):
        if x != y:
            return label
    return "same"

if __name__ == "__main__":
    print(kind("2.4.1", "3.0.0"), kind("2.4.1", "2.4.9"))
