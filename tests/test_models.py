from __future__ import annotations
import pytest
from relayout._models import LayoutMap


def test_builds_correct_a_to_b(test_layout: LayoutMap) -> None:
    assert test_layout.a_to_b == {"q": "й", "w": "ц", "e": "у", "r": "к", "t": "е", "y": "н"}


def test_builds_correct_b_to_a(test_layout: LayoutMap) -> None:
    assert test_layout.b_to_a == {"й": "q", "ц": "w", "у": "e", "к": "r", "е": "t", "н": "y"}


def test_exclusive_a_contains_only_a_chars(test_layout: LayoutMap) -> None:
    assert test_layout.exclusive_a == frozenset({"q", "w", "e", "r", "t", "y"})


def test_exclusive_b_contains_only_b_chars(test_layout: LayoutMap) -> None:
    assert test_layout.exclusive_b == frozenset({"й", "ц", "у", "к", "е", "н"})


def test_exclusive_sets_are_disjoint(test_layout: LayoutMap) -> None:
    assert test_layout.exclusive_a.isdisjoint(test_layout.exclusive_b)


def test_layout_id_a(test_layout: LayoutMap) -> None:
    assert test_layout.layout_id_a() == "a_side"


def test_layout_id_b(test_layout: LayoutMap) -> None:
    assert test_layout.layout_id_b() == "b_side"


def test_raises_on_unequal_length() -> None:
    with pytest.raises(ValueError):
        LayoutMap.from_parallel_strings("x", ("a", "b"), "qw", "1")


def test_raises_on_duplicate_in_a() -> None:
    with pytest.raises(ValueError):
        LayoutMap.from_parallel_strings("x", ("a", "b"), "qq", "12")


def test_raises_on_duplicate_in_b() -> None:
    with pytest.raises(ValueError):
        LayoutMap.from_parallel_strings("x", ("a", "b"), "qw", "11")
