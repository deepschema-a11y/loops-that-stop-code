"""policy_check.py - reject a run request that lacks limits."""
def problems(req):
    out = [f"missing {k}" for k in ("max_turns", "max_usd", "timeout_min", "check",
                                    "owner") if not req.get(k)]
    if req.get("can_merge"):
        out.append("merge permission is not allowed")
    return out

if __name__ == "__main__":
    print(problems({"max_turns": 20, "check": "make check", "can_merge": True}))
