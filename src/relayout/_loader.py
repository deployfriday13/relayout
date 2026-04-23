from __future__ import annotations
import tomllib
from pathlib import Path

from ._models import LayoutMap


def load_layout(path: Path) -> LayoutMap:
    with open(path, "rb") as f:
        data = tomllib.load(f)
    
    meta = data["meta"]
    mappings = data["mappings"]

    layout_ids: tuple[str, str] = (meta["layouts"][0], meta["layouts"][1])

    return LayoutMap.from_parallel_strings(
        id=meta["id"],
        layout_ids=layout_ids,
        chars_a=mappings[layout_ids[0]],
        chars_b=mappings[layout_ids[1]]
    )