from __future__ import annotations
import pytest
from pathlib import Path
from relayout._models import LayoutMap


FIXTURE_DIR = Path(__file__).parent / "fixtures"

@pytest.fixture
def test_layout() -> LayoutMap:
    return LayoutMap.from_parallel_strings(
        id="test_ab",
        layout_ids=("a_side", "b_side"),
        chars_a="qwerty",
        chars_b="йцукен",
    )


@pytest.fixture
def fixture_toml_path() -> Path:
    return FIXTURE_DIR / "test_layout.toml"
