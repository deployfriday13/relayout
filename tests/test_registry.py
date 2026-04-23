from __future__ import annotations
import pytest
from relayout._registry import get_layout, register_layout, list_layouts
from relayout._models import LayoutMap


def test_get_builtin_layout() -> None:
    layout = get_layout("en_ru")
    assert layout.id == "en_ru"


def test_get_layout_is_cached() -> None:
    a = get_layout("en_ru")
    b = get_layout("en_ru")
    assert a is b


def test_get_unknown_layout_raises() -> None:
    with pytest.raises(LookupError):
        get_layout("nonexistent")


def test_register_custom_layout() -> None:
    custom = LayoutMap.from_parallel_strings(
        id="custom",
        layout_ids=("x", "y"),
        chars_a="ab",
        chars_b="12",
    )
    register_layout(custom)
    assert get_layout("custom") is custom


def test_list_layouts_contains_en_ru() -> None:
    assert "en_ru" in list_layouts()
