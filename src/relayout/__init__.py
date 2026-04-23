from __future__ import annotations
from ._models import LayoutMap
from ._registry import get_layout, register_layout, list_layouts
from ._detector import FrequencyDetector
from ._converter import CharConverter


_default_detector = FrequencyDetector()
_default_converter = CharConverter()


def fix(
    text: str,
    layout_id: str = "en_ru",
    *, 
    detector: FrequencyDetector | None = None, 
    converter: CharConverter | None = None) -> str:
    layout_map = get_layout(layout_id)
    d = detector or _default_detector
    source_id = d.detect(text, layout_map)

    if source_id is None:
        return text
    
    c = converter or _default_converter
    return c.convert(text, source_id, layout_map)


def detect(
    text: str,
    layout_id: str = "en_ru",
    *,
    detector: FrequencyDetector | None = None,

) -> str | None:
    layout_map = get_layout(layout_id)
    d = detector or _default_detector
    return d.detect(text, layout_map)


def convert(
    text: str,
    source_id: str,
    layout_id: str = "en_ru",
    *,
    converter: CharConverter | None = None,

)-> str:
    layout_map = get_layout(layout_id)
    c = converter or _default_converter
    return c.convert(text, source_id, layout_map)


__all__ = [
    "fix", "detect", "convert",
    "list_layouts", "register_layout",
    "LayoutMap", "FrequencyDetector", "CharConverter",
]
