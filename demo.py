"""Where each sort wins, measured on the same data."""
import random
import time

from sortalgs import counting_sort, merge_sort, quick_sort, radix_sort

rng = random.Random(0)


def best(fn, values, repeats=3):
    times = []
    for _ in range(repeats):
        t0 = time.perf_counter()
        out = fn(values)
        times.append(time.perf_counter() - t0)
    return min(times), out


print("100,000 random integers in 0..1,000,000")
values = [rng.randint(0, 1_000_000) for _ in range(100_000)]
expected = sorted(values)
print(f"{'algorithm':<16}{'ms':>9}{'correct':>9}")
for name, fn in (("counting sort", counting_sort), ("radix sort", radix_sort),
                 ("merge sort", merge_sort), ("quick sort", quick_sort),
                 ("builtin sorted", sorted)):
    elapsed, out = best(fn, values)
    print(f"{name:<16}{elapsed * 1000:>9.1f}{str(out == expected):>9}")

print()
print("the same algorithms on already sorted data")
ordered = list(range(100_000))
print(f"{'algorithm':<16}{'ms':>9}{'correct':>9}")
for name, fn in (("counting sort", counting_sort), ("radix sort", radix_sort),
                 ("merge sort", merge_sort), ("quick sort", quick_sort),
                 ("builtin sorted", sorted)):
    elapsed, out = best(fn, ordered)
    print(f"{name:<16}{elapsed * 1000:>9.1f}{str(out == ordered):>9}")

print()
print("strings: only the comparison sorts can play")
words = ["".join(rng.choice("abcdefgh") for _ in range(8)) for _ in range(50_000)]
print(f"{'algorithm':<16}{'ms':>9}{'correct':>9}")
for name, fn in (("merge sort", merge_sort), ("quick sort", quick_sort),
                 ("builtin sorted", sorted)):
    elapsed, out = best(fn, words)
    print(f"{name:<16}{elapsed * 1000:>9.1f}{str(out == sorted(words)):>9}")

print()
print("counting sort pays for the value range: same 100,000 items, different ranges")
for top in (1_000, 1_000_000, 100_000_000):
    sample = [rng.randint(0, top) for _ in range(100_000)]
    count_ms = best(counting_sort, sample)[0] * 1000
    radix_ms = best(radix_sort, sample)[0] * 1000
    print(f"  values up to {top:>11,}: counting {count_ms:>7.1f} ms, radix {radix_ms:>7.1f} ms")
