"""drill.py - confirm the protect hook refuses a protected path."""
import json
import pathlib
import subprocess
import sys

def refuses(hook, path):
    event = json.dumps({"tool_input": {"file_path": path}})
    done = subprocess.run([sys.executable, hook], input=event, text=True,
                          capture_output=True)
    return done.returncode == 2

if __name__ == "__main__":
    here = pathlib.Path(__file__).with_name("protect.py")
    print(refuses(str(here), "migrations/001.sql"),
          refuses(str(here), "src/app.py"))
