"""review_gate.py - block only on findings that quote a line from the diff."""
def real_findings(findings, diff):
    added = {l[1:].strip() for l in diff.splitlines() if l.startswith(("+", "-"))}
    return [f for f in findings if f["quote"].strip() in added]

if __name__ == "__main__":
    print(real_findings([{"quote": "return 409"}, {"quote": "invented()"}],
                        "+    return 409\n"))
