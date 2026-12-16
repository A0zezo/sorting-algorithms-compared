"""Four sorts: two that use the values as indexes, two that compare.

counting_sort and radix_sort need non-negative integers; merge_sort and quick_sort take anything
comparable. All return a new list and leave the input alone.
"""
from __future__ import annotations


def _check_ints(values):
    for value in values:
        if not isinstance(value, int) or isinstance(value, bool):
            raise TypeError("this sort needs integers")
        if value < 0:
            raise ValueError("this sort needs non-negative integers")


def counting_sort(values, max_value: int | None = None):
    """O(n + k). Only for non-negative integers, and only when k is not absurd."""
    values = list(values)
    if not values:
        return []
    _check_ints(values)
    top = max_value if max_value is not None else max(values)
    if top < max(values):
        raise ValueError("max_value is smaller than the largest value")
    counts = [0] * (top + 1)
    for value in values:
        counts[value] += 1
    out = []
    for value, count in enumerate(counts):
        if count:
            out.extend([value] * count)
    return out


def radix_sort(values, base: int = 256):
    """LSD radix sort: one bucket pass per digit, least significant first."""
    values = list(values)
    if not values:
        return []
    _check_ints(values)
    if base < 2:
        raise ValueError("base must be at least 2")
    out = values
    place = 1
    top = max(values)
    while True:
        buckets = [[] for _ in range(base)]
        for value in out:
            buckets[(value // place) % base].append(value)
        out = [value for bucket in buckets for value in bucket]
        if top // place == 0:
            return out
        place *= base


def merge_sort(values):
    def sort(items):
        if len(items) <= 1:
            return items
        middle = len(items) // 2
        left, right = sort(items[:middle]), sort(items[middle:])
        merged = []
        i = j = 0
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                j += 1
        merged.extend(left[i:])
        merged.extend(right[j:])
        return merged

    return sort(list(values))


def quick_sort(values):
    """Three-way quicksort, iterative, recursing into the smaller side via the stack."""
    values = list(values)
    if len(values) <= 1:
        return values
    stack = [(0, len(values) - 1)]
    while stack:
        low, high = stack.pop()
        while low < high:
            pivot = values[(low + high) // 2]
            less, equal, greater = low, low, high
            while equal <= greater:
                if values[equal] < pivot:
                    values[less], values[equal] = values[equal], values[less]
                    less += 1
                    equal += 1
                elif values[equal] > pivot:
                    values[equal], values[greater] = values[greater], values[equal]
                    greater -= 1
                else:
                    equal += 1
            if less - low < high - greater:
                stack.append((low, less - 1))
                low = greater + 1
            else:
                stack.append((greater + 1, high))
                high = less - 1
    return values
