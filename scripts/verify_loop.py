"""verify_loop.py - agent and checker are injected, so it can be tested."""
def loop(agent, check, task, tries=3):
    feedback = ""
    for attempt in range(1, tries + 1):
        agent(task, feedback)
        ok, output = check()
        if ok:
            return "done", attempt
        if output == feedback:
            return "blocked", attempt
        feedback = output
    return "exhausted", tries

if __name__ == "__main__":
    results = iter([(False, "2 failed"), (False, "1 failed"), (True, "")])
    print(loop(lambda t, f: None, lambda: next(results), "fix fares"))
