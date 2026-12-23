"""release_notes.py - draft notes from commit subjects since a tag."""
import subprocess

def draft(subjects):
    fixes = [s[4:].strip() for s in subjects if s.startswith("fix:")]
    feats = [s[5:].strip() for s in subjects if s.startswith("feat:")]
    parts = [("New", feats), ("Fixed", fixes)]
    return "\n".join(f"## {t}\n" + "\n".join(f"- {i}" for i in items)
                     for t, items in parts if items)

if __name__ == "__main__":
    print(draft(["feat: seat map", "fix: zero seats", "chore: tidy"]))
