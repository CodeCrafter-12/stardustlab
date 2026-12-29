import pytest

from stardustlab.compare import (
    bias_notes, compare_groups, compare_stars, group_by,
    method_shares, missing_fraction, summarize)
from stardustlab.core.exceptions import ValidationError

ROWS = [
    {"kind": "a", "size": "1"},
    {"kind": "a", "size": "3"},
    {"kind": "b", "size": ""},
]


def test_summarize_skips_blanks():
    stats = summarize(ROWS, "size")
    assert stats["count"] == 2
    assert stats["missing"] == 1
    assert stats["median"] == 2


def test_group_by():
    assert len(group_by(ROWS, "kind")["a"]) == 2


def test_groups_without_numbers_are_left_out():
    assert list(compare_groups(ROWS, "kind", "size")) == ["a"]


def test_missing_fraction():
    assert missing_fraction(ROWS, "size") == pytest.approx(1 / 3)


def test_method_shares_add_to_one():
    shares = method_shares(ROWS, column="kind")
    assert sum(shares.values()) == pytest.approx(1)
    assert list(shares) == ["a", "b"]


def test_unknown_column_raises():
    with pytest.raises(ValidationError):
        summarize(ROWS, "colour")


def test_compare_stars():
    result = compare_stars("Sirius", "Vega")
    assert result["brightness_ratio"] > 1


def test_bias_notes():
    assert bias_notes("exoplanets")
    assert bias_notes("unknown") == ()
