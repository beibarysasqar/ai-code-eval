import pytest
from conftest import load


def parse(s):
    return load("p07").parse_duration(s)


def test_example():
    assert parse("1h30m") == 5400


@pytest.mark.parametrize(
    "s, expected",
    [
        ("0s", 0),
        ("1h1s", 3601),
        ("100m", 6000),
    ],
    ids=["zero", "skip_minutes", "minutes_over_59"],
)
def test_valid(s, expected):
    assert parse(s) == expected


@pytest.mark.parametrize(
    "s",
    ["", "30m1h", "5x", "-5s"],
    ids=["empty", "wrong_order", "unknown_unit", "negative"],
)
def test_invalid(s):
    with pytest.raises(ValueError):
        parse(s)
