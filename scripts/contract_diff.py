"""contract_diff.py - breaking changes between two simple response schemas."""
def breaking(old, new):
    out = []
    for name, kind in old.items():
        if name not in new:
            out.append(f"removed {name}")
        elif new[name] != kind:
            out.append(f"{name}: {kind} became {new[name]}")
    return out

if __name__ == "__main__":
    print(breaking({"id": "int", "price": "int"}, {"id": "str", "fee": "int"}))
