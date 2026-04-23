from __future__ import annotations
from ._models import LayoutMap


class CharConverter:
    def convert(self, text: str, source_id: str, layout_map: LayoutMap) -> str:
        if source_id == layout_map.layout_id_a():
            mapping = layout_map.a_to_b
        elif source_id == layout_map.layout_id_b():
            mapping = layout_map.b_to_a
        else:
            raise ValueError(f"{source_id!r} is not in layout {layout_map.id!r}")

        table = {ord(k): v for k, v in mapping.items()}
        return text.translate(table)
