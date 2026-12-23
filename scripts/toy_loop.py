"""toy_loop.py - the shape of an agent loop, with a fake model and tool."""
def run(decide, act, check, max_steps=10):
    history = []
    for step in range(1, max_steps + 1):
        action = decide(history)
        if action is None:
            break
        history.append((action, act(action)))
        if check(history):
            return "done", step
    return ("stopped_early" if len(history) < max_steps else "out_of_steps"), len(history)

if __name__ == "__main__":
    state = {"n": 0}
    def act(_):
        state["n"] += 1
        return state["n"]
    print(run(lambda h: "inc", act, lambda h: h[-1][1] >= 3))
    print(run(lambda h: "inc", act, lambda h: False, max_steps=4))
