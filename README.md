# sorting-algorithms-compared

Four sorts measured on the same data: counting sort and LSD radix sort, which use the values as
indexes, against merge sort and quick sort, which compare. The demo shows where each one wins and
where it stops being usable at all.

## Layout

```
sortalgs/sorting.py   counting_sort, radix_sort, merge_sort, quick_sort
tests/test_sorting.py 9 tests: agreement with sorted(), duplicates, extremes, mutation, validation
demo.py               the runs whose output is below
```

## Run it

```
pip install -r requirements.txt
python demo.py
python -m pytest -q
```

## Real output

`python demo.py`:

```
100,000 random integers in 0..1,000,000
algorithm              ms  correct
counting sort        58.4     True
radix sort           54.3     True
merge sort          291.2     True
quick sort          276.5     True
builtin sorted       14.6     True

the same algorithms on already sorted data
algorithm              ms  correct
counting sort        27.6     True
radix sort           43.5     True
merge sort          170.2     True
quick sort          210.3     True
builtin sorted        0.6     True

strings: only the comparison sorts can play
algorithm              ms  correct
merge sort          145.7     True
quick sort          133.0     True
builtin sorted        9.5     True

counting sort pays for the value range: same 100,000 items, different ranges
  values up to       1,000: counting    17.2 ms, radix    40.1 ms
  values up to   1,000,000: counting    60.8 ms, radix    54.0 ms
  values up to 100,000,000: counting  3264.2 ms, radix    65.8 ms
```

`python -m pytest -q`:

```
9 passed in 0.02s
```

## What the numbers say

- 100,000 random integers take 27.6 ms with counting sort, 43.5 ms with radix, 170.2 ms with merge
  sort and 210.3 ms with quick sort, against 14.6 ms for the builtin.
- On already sorted input the two linear sorts keep their cost (27.6 and 43.5 ms) while merge sort
  and quick sort both slow down; quick sort's three-way partitioning keeps it from going quadratic,
  but Python's constant factors dominate.
- Counting sort's memory is the value range, not the item count: the same 100,000 items take 17.2 ms
  when values are under 1,000 and 3,264 ms when they reach 100,000,000, while radix sort stays
  between 40 and 66 ms because it only ever allocates 256 buckets.
- On strings only the comparison sorts apply, at 145.7 ms for merge and 133.0 ms for quick against
  9.5 ms for the builtin.

## Limits

- Pure Python loops throughout, so the builtin wins by an order of magnitude. These are teaching
  implementations, not replacements.
- Radix sort handles non-negative integers only, and its base is fixed per call.
- Quick sort uses a middle pivot: no median-of-three, no insertion-sort cutoff for small partitions.
- Merge sort allocates new lists at every level rather than sorting in place.
