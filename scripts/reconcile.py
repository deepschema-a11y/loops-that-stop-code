"""reconcile.py - compare totals and counts of old and new pipeline output."""
def reconcile(old, new, key="id", amount="cents"):
    o, n = {r[key]: r[amount] for r in old}, {r[key]: r[amount] for r in new}
    return {"missing": sorted(set(o) - set(n)), "extra": sorted(set(n) - set(o)),
            "changed": sorted(k for k in set(o) & set(n) if o[k] != n[k]),
            "total_diff": sum(n.values()) - sum(o.values())}

if __name__ == "__main__":
    print(reconcile([{"id": 1, "cents": 500}, {"id": 2, "cents": 700}],
                    [{"id": 1, "cents": 500}, {"id": 2, "cents": 690}]))
