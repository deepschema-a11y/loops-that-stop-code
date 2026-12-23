"""reach.py - list secrets-like variables and sensitive files visible to a run."""
import os
import re

SECRET = re.compile(r"(KEY|TOKEN|SECRET|PASSWORD|CREDENTIAL)", re.I)
PATHS = ["~/.ssh", "~/.aws", "~/.npmrc", "~/.netrc", "~/.kube/config"]

def visible(env, exists=os.path.exists):
    names = sorted(k for k in env if SECRET.search(k))
    files = [p for p in PATHS if exists(os.path.expanduser(p))]
    return names, files

if __name__ == "__main__":
    names, files = visible(os.environ)
    print("variables:", names)
    print("paths:", files)
