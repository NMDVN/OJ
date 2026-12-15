import time
import platform
import os

print("CPU:", platform.processor())
print("CPU count:", os.cpu_count())

n = 50_000_000

for i in range(3):
    s = 0
    t = time.perf_counter()

    for j in range(n):
        s += j

    dt = time.perf_counter() - t
    print(f"Python run {i + 1}: {dt:.3f}s")
