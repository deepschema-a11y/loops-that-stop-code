"""unchanged.py - confirm a read-only run left the tree as it found it."""
import subprocess

def tree_state():
    return subprocess.run(["git", "status", "--porcelain"], capture_output=True,
                          text=True).stdout

def read_only(run, state=tree_state):
    before = state()
    run()
    return state() == before

if __name__ == "__main__":
    print(read_only(lambda: None))
