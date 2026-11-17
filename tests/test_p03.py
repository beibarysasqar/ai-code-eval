import pytest
from conftest import load


def test_example():
    result = load("p03").word_counts("The cat, the hat.")
    assert result == {"the": 2, "cat": 1, "hat": 1}


@pytest.mark.parametrize(
    "text, expected",
    [
        ("", {}),
        ("!!, .", {}),
        ("Go GO go", {"go": 3}),
        ("well-known", {"well": 1, "known": 1}),
    ],
    ids=["empty", "only_punctuation", "mixed_case", "hyphen_splits"],
)
def test_edges(text, expected):
    assert load("p03").word_counts(text) == expected


def test_large():
    assert load("p03").word_counts("word " * 200_000) == {"word": 200_000}
