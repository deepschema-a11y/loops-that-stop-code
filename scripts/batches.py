"""batches.py - split a file list into independent batches for separate runs."""
def batches(files, size=10):
    ordered = sorted(files)
    return [ordered[i:i + size] for i in range(0, len(ordered), size)]

if __name__ == "__main__":
    print(batches([f"m{i:02}.py" for i in range(23)], 10))
