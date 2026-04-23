from __future__ import annotations
from pathlib import Path
from ._models import LayoutMap
from ._loader import load_layout

_BUILTIN_DIR: Path = Path(__file__).parent / "layouts"
_cache: dict[str, LayoutMap] = {}


def get_layout(layout_id: str) -> LayoutMap:
    if layout_id not in _cache:
        path = _BUILTIN_DIR / f"{layout_id}.toml"

        if not path.exists():
            raise LookupError(f"No layout found for id: {layout_id!r}")
        
        _cache[layout_id] = load_layout(path)
    
    return _cache[layout_id]


def register_layout(layout_map: LayoutMap) -> None:
    _cache[layout_map.id] = layout_map


def list_layouts() -> list[str]:
    return sorted(p.stem for p in _BUILTIN_DIR.glob("*.toml"))
