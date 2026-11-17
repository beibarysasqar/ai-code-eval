import pytest
from conftest import load


def merge(a, b):
    return load("p04").merge_stock(a, b)


def test_example():
    result = merge({"apple": 3, "pear": 1}, {"apple": 2, "plum": 4})
    assert result == {"apple": 5, "pear": 1, "plum": 4}


@pytest.mark.parametrize(
    "a, b, expected",
    [
        ({}, {}, {}),
        ({"apple": 2}, {"apple": -2}, {}),
        ({"apple": 1}, {"apple": -5, "pear": 3}, {"pear": 3}),
    ],
    ids=["both_empty", "zero_total_dropped", "negative_total_dropped"],
)
def test_edges(a, b, expected):
    assert merge(a, b) == expected


def test_inputs_not_modified():
    a = {"apple": 1}
    b = {"apple": 2, "pear": 1}
    merge(a, b)
    assert a == {"apple": 1}
    assert b == {"apple": 2, "pear": 1}


def test_large():
    a = {f"item{n}": 1 for n in range(10**5)}
    result = merge(a, dict(a))
    assert len(result) == 10**5
    assert set(result.values()) == {2}
