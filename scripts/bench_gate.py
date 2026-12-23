"""bench_gate.py - median of several timings against a limit in milliseconds."""
import statistics
import sys
import time

def median_ms(fn, runs=7):
    times = []
    for _ in range(runs):
        start = time.perf_counter()
        fn()
        times.append((time.perf_counter() - start) * 1000)
    return statistics.median(times)

if __name__ == "__main__":
    value = median_ms(lambda: sorted(range(200000), reverse=True))
    print(f"{value:.1f} ms")
    sys.exit(0 if value < float(sys.argv[1] if len(sys.argv) > 1 else 200) else 1)
