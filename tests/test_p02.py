import pytest
from conftest import load


def test_example():
    assert load("p02").chunk([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]


@pytest.mark.parametrize(
    "items, size, expected",
    [
        ([], 3, []),
        ([1, 2, 3, 4], 2, [[1, 2], [3, 4]]),
        ([1, 2], 5, [[1, 2]]),
    ],
    ids=["empty", "exact_multiple", "size_bigger_than_list"],
)
def test_edges(items, size, expected):
    assert load("p02").chunk(items, size) == expected


@pytest.mark.parametrize("size", [0, -1], ids=["zero", "negative"])
def test_bad_size(size):
    with pytest.raises(ValueError):
        load("p02").chunk([1, 2, 3], size)


def test_large():
    result = load("p02").chunk(list(range(10**5)), 3)
    assert len(result) == 33334
    assert result[0] == [0, 1, 2]
    assert result[-1] == [99999]
