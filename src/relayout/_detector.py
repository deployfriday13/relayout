from __future__ import annotations
from ._models import LayoutMap


class FrequencyDetector:
    def __init__(self, min_evidence: int = 1) -> None:
        self.min_evidence = min_evidence
    
    def detect(self, text: str, layout_map: LayoutMap) -> str | None:
        count_a = 0
        count_b = 0

        for char in text:
            if char in layout_map.exclusive_a:
                count_a += 1
            elif char in layout_map.exclusive_b:
                count_b += 1
        
        total = count_a + count_b

        if total < self.min_evidence or count_a == count_b:
            return None
        
        return layout_map.layout_id_a() if count_a > count_b else layout_map.layout_id_b()

