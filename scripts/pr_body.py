"""pr_body.py - build a description from facts recorded by the runner."""
def body(goal, files, checks, untested, usd):
    lines = [f"## Goal\n{goal}", "## Changed"] + [f"- {f}" for f in files]
    lines += ["## Checks run"] + [f"- {k}: {v}" for k, v in checks.items()]
    lines += ["## Not checked"] + [f"- {u}" for u in untested or ["nothing listed"]]
    lines.append(f"## Run cost\n${usd:.2f} (estimate)")
    return "\n".join(lines)

if __name__ == "__main__":
    print(body("Refuse sold-out bookings", ["booking.py"], {"pytest": "passed"},
               ["load behaviour"], 0.84))
