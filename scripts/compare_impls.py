"""compare_impls.py - run two commands on each input and compare output."""
import subprocess

def mismatches(old_cmd, new_cmd, inputs, execute=subprocess.run):
    bad = []
    for text in inputs:
        a = execute(old_cmd, input=text, capture_output=True, text=True)
        b = execute(new_cmd, input=text, capture_output=True, text=True)
        if (a.stdout, a.returncode) != (b.stdout, b.returncode):
            bad.append(text)
    return bad

if __name__ == "__main__":
    echo = ["python3", "-c", "print(input())"]
    print(mismatches(echo, echo, ["abc", "123"]))
