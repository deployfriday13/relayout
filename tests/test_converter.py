from __future__ import annotations
import pytest
from relayout._converter import CharConverter
from relayout._models import LayoutMap


def test_converts_a_to_b(test_layout: LayoutMap) -> None:
    assert CharConverter().convert("qwerty", "a_side", test_layout) == "йцукен"


def test_converts_b_to_a(test_layout: LayoutMap) -> None:
    assert CharConverter().convert("йцукен", "b_side", test_layout) == "qwerty"


def test_unmapped_chars_pass_through(test_layout: LayoutMap) -> None:
    assert CharConverter().convert("123 q", "a_side", test_layout) == "123 й"


def test_empty_string_returns_empty(test_layout: LayoutMap) -> None:
    assert CharConverter().convert("", "a_side", test_layout) == ""


def test_roundtrip(test_layout: LayoutMap) -> None:
    original = "qwerty"
    converted = CharConverter().convert(original, "a_side", test_layout)
    assert CharConverter().convert(converted, "b_side", test_layout) == original


def test_invalid_source_id_raises(test_layout: LayoutMap) -> None:
    with pytest.raises(ValueError):
        CharConverter().convert("qwerty", "bad_id", test_layout)
