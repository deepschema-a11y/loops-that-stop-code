"""review_order.py - sort changed files into the order to read them."""
def rank(path):
    if "test" in path:
        return 0
    if path.endswith((".yml", ".yaml", ".toml", ".lock", "requirements.txt", ".json")):
        return 1
    return 2

if __name__ == "__main__":
    print(sorted(["app/fare.py", "ci.yml", "tests/test_fare.py"], key=rank))
