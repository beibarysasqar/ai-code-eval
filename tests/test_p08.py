import pytest
from conftest import load


def test_example():
    result = load("p08").group_by_initial(["Apple", "bus", "avocado"])
    assert result == {"a": ["Apple", "avocado"], "b": ["bus"]}


@pytest.mark.parametrize(
    "words, expected",
    [
        ([], {}),
        (["", "a", ""], {"a": ["a"]}),
        (["1st", "2nd", "1a"], {"1": ["1st", "1a"], "2": ["2nd"]}),
        (["b", "B", "b"], {"b": ["b", "B", "b"]}),
    ],
    ids=["empty", "empty_strings_skipped", "non_letter_first", "duplicates_kept"],
)
def test_edges(words, expected):
    assert load("p08").group_by_initial(words) == expected


def test_large():
    words = [f"a{i}" for i in range(10**5)]
    result = load("p08").group_by_initial(words)
    assert list(result) == ["a"]
    assert result["a"] == words
