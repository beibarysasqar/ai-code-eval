import pytest
from conftest import load


def test_example():
    assert load("p02").run_lengths([1, 1, 2, 1]) == [(1, 2), (2, 1), (1, 1)]


@pytest.mark.parametrize(
    "items, expected",
    [
        ([], []),
        (["a"], [("a", 1)]),
        ([0, 0, -1], [(0, 2), (-1, 1)]),
        (["x", "y", "x", "y"], [("x", 1), ("y", 1), ("x", 1), ("y", 1)]),
    ],
    ids=["empty", "single", "zero_and_negative", "no_neighbours_equal"],
)
def test_edges(items, expected):
    assert load("p02").run_lengths(items) == expected


def test_large():
    assert load("p02").run_lengths([7] * 10**5) == [(7, 100000)]
