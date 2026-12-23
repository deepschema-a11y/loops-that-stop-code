"""characterise.py - record current outputs, then compare after a change."""
import json

def record(fn, inputs):
    out = {}
    for args in inputs:
        try:
            out[json.dumps(args)] = ["ok", fn(*args)]
        except Exception as exc:
            out[json.dumps(args)] = ["error", type(exc).__name__]
    return out

def differences(before, after):
    return {k: (before[k], after.get(k)) for k in before if before[k] != after.get(k)}

if __name__ == "__main__":
    old = record(lambda a, b: a // b, [[7, 2], [1, 0]])
    new = record(lambda a, b: a / b, [[7, 2], [1, 0]])
    print(differences(old, new))
