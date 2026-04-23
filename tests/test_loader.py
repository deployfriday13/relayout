from __future__ import annotations
import pytest
from pathlib import Path
from relayout._loader import load_layout
from relayout._models import LayoutMap


def test_loads_layout_from_toml(fixture_toml_path: Path) -> None:
    layout = load_layout(fixture_toml_path)
    assert isinstance(layout, LayoutMap)


def test_loaded_layout_has_correct_id(fixture_toml_path: Path) -> None:
    layout = load_layout(fixture_toml_path)
    assert layout.id == "test_ab"


def test_loaded_layout_has_correct_layout_ids(fixture_toml_path: Path) -> None:
    layout = load_layout(fixture_toml_path)
    assert layout.layout_ids == ("a_side", "b_side")


def test_loaded_layout_has_correct_mapping(fixture_toml_path: Path) -> None:
    layout = load_layout(fixture_toml_path)
    assert layout.a_to_b["q"] == "й"


def test_raises_on_missing_file() -> None:
    with pytest.raises(FileNotFoundError):
        load_layout(Path("nonexistent.toml"))
