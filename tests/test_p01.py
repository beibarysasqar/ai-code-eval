import pytest
from conftest import load


def second_largest(nums):
    return load("p01").second_largest(nums)


def test_example():
    assert second_largest([4, 1, 7, 7, 2]) == 4


@pytest.mark.parametrize(
    "nums, expected",
    [
        ([], None),
        ([5], None),
        ([9, 9, 8], 8),
        ([-3, -1, -2], -2),
    ],
    ids=["empty", "single", "duplicate_max", "negatives"],
)
def test_edges(nums, expected):
    assert second_largest(nums) == expected


def test_does_not_modify_input():
    nums = [3, 1, 2]
    second_largest(nums)
    assert nums == [3, 1, 2]


def test_large():
    assert second_largest(list(range(10**5))) == 99998
