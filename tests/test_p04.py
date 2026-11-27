import pytest
from conftest import load


def moving_average(nums, k):
    return load("p04").moving_average(nums, k)


def test_example():
    assert moving_average([1, 2, 3, 4], 2) == pytest.approx([1.5, 2.5, 3.5])


@pytest.mark.parametrize(
    "nums, k, expected",
    [
        ([2, 4, 6], 3, [4.0]),
        ([5, -5], 3, []),
        ([-2, 0, 2, -4], 2, [-1.0, 1.0, -1.0]),
    ],
    ids=["k_equals_len", "k_bigger_than_len", "negatives_and_zero"],
)
def test_edges(nums, k, expected):
    assert moving_average(nums, k) == pytest.approx(expected)


@pytest.mark.parametrize("k", [0, -2], ids=["zero", "negative"])
def test_bad_k(k):
    with pytest.raises(ValueError):
        moving_average([1, 2, 3], k)


def test_large():
    # summing every window from scratch is ~2.5 * 10^9 additions here
    result = moving_average([1.0] * 10**5, 50_000)
    assert len(result) == 50_001
    assert result == pytest.approx([1.0] * 50_001)
