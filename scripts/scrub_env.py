"""scrub_env.py - pass only an allowed set of variables to a child process."""
import os
import subprocess
import sys

ALLOW = {"PATH", "HOME", "LANG", "TERM", "ANTHROPIC_API_KEY", "OPENAI_API_KEY"}

def clean(env, allow=ALLOW):
    return {k: v for k, v in env.items() if k in allow}

if __name__ == "__main__":
    if len(sys.argv) > 1:
        sys.exit(subprocess.run(sys.argv[1:], env=clean(os.environ)).returncode)
    print(sorted(clean(os.environ)))
