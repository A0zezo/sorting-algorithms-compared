import random

import pytest

from sortalgs import counting_sort, merge_sort, quick_sort, radix_sort

INT_SORTS = (counting_sort, radix_sort, merge_sort, quick_sort)


def test_against_the_builtin_on_random_data():
    rng = random.Random(0)
    for _ in range(50):
        values = [rng.randint(0, 500) for _ in range(rng.randint(0, 60))]
        expected = sorted(values)
        for sort in INT_SORTS:
            assert sort(values) == expected, sort.__name__


def test_duplicates_and_extremes():
    values = [5, 0, 5, 3, 0, 3, 5]
    for sort in INT_SORTS:
        assert sort(values) == sorted(values)


def test_empty_and_single():
    for sort in INT_SORTS:
        assert sort([]) == []
        assert sort([7]) == [7]


def test_input_is_not_mutated():
    values = [3, 1, 2]
    for sort in INT_SORTS:
        sort(values)
        assert values == [3, 1, 2]


def test_already_sorted_and_reversed():
    ascending = list(range(100))
    descending = list(reversed(ascending))
    for sort in INT_SORTS:
        assert sort(ascending) == ascending
        assert sort(descending) == ascending


def test_counting_sort_respects_max_value():
    assert counting_sort([1, 2, 1], max_value=5) == [1, 1, 2]
    with pytest.raises(ValueError):
        counting_sort([1, 9], max_value=5)


def test_radix_sort_with_small_bases():
    rng = random.Random(1)
    values = [rng.randint(0, 10000) for _ in range(200)]
    assert radix_sort(values, base=2) == sorted(values)
    assert radix_sort(values, base=10) == sorted(values)


def test_integer_sorts_reject_bad_input():
    for sort in (counting_sort, radix_sort):
        with pytest.raises(TypeError):
            sort([1.5, 2])
        with pytest.raises(ValueError):
            sort([-1, 2])
    with pytest.raises(ValueError):
        radix_sort([1, 2], base=1)


def test_comparison_sorts_handle_strings():
    words = ["pear", "apple", "fig", "apple"]
    assert merge_sort(words) == sorted(words)
    assert quick_sort(words) == sorted(words)
