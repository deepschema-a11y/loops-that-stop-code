"""affected.py - choose test files for changed source files by naming."""
import pathlib

def affected(changed, tests):
    stems = {pathlib.Path(c).stem for c in changed if c.endswith(".py")}
    chosen = [t for t in tests
              if pathlib.Path(t).stem.removeprefix("test_") in stems or t in changed]
    return sorted(chosen) or sorted(tests)

if __name__ == "__main__":
    print(affected(["app/fare.py"], ["tests/test_fare.py", "tests/test_refund.py"]))
