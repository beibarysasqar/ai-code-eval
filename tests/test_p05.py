import pytest
from conftest import load


def test_example():
    assert load("p05").first_most_common("abca b") == "a"


@pytest.mark.parametrize(
    "s, expected",
    [
        ("", None),
        ("  \t\n", None),
        ("xyyx", "x"),
        ("aAA", "A"),
    ],
    ids=["empty", "only_whitespace", "tie_earliest_wins", "case_sensitive"],
)
def test_edges(s, expected):
    assert load("p05").first_most_common(s) == expected


def test_large():
    # 20000 different CJK characters, 5 times each, plus one extra copy of one of them.
    # Not bigger on purpose: max(s, key=s.count) runs fully in C, and the signal-based
    # timeout can't interrupt it, so a 10^6 input just hangs instead of failing.
    chars = "".join(chr(0x4E00 + i) for i in range(20_000))
    winner = chr(0x4E00 + 12_345)
    assert load("p05").first_most_common(chars * 5 + winner) == winner
