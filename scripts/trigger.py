"""trigger.py - decide whether an issue may start an agent run."""
TRUSTED = {"OWNER", "MEMBER", "COLLABORATOR"}

def allowed(event, label="agent-ok"):
    labels = {l["name"] for l in event.get("labels", [])}
    return event.get("author_association") in TRUSTED and label in labels

if __name__ == "__main__":
    print(allowed({"author_association": "NONE", "labels": [{"name": "agent-ok"}]}))
    print(allowed({"author_association": "MEMBER", "labels": [{"name": "agent-ok"}]}))
