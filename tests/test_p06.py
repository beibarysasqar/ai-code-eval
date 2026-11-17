import pytest
from conftest import load


def longest_rise(nums):
    return load("p06").longest_rise(nums)


def test_example():
    assert longest_rise([1, 2, 2, 3, 4, 5, 0]) == 4


@pytest.mark.parametrize(
    "nums, expected",
    [
        ([], 0),
        ([42], 1),
        ([3, 3, 3], 1),
        ([-5, -3, -1, 0], 4),
    ],
    ids=["empty", "single", "all_equal", "negatives_and_zero"],
)
def test_edges(nums, expected):
    assert longest_rise(nums) == expected


def test_large():
    # a fully increasing list is the worst case for "restart from every index"
    assert longest_rise(list(range(10**5))) == 100000
