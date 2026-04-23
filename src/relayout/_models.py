from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class LayoutMap:
    id: str
    layout_ids: tuple[str, str]
    a_to_b: dict[str, str]
    b_to_a: dict[str, str]
    exclusive_a: frozenset[str]
    exclusive_b: frozenset[str]


    @staticmethod
    def from_parallel_strings(
        id: str,
        layout_ids: tuple[str, str],
        chars_a: str,
        chars_b: str
    ) -> "LayoutMap":
        "Build from two equal-length parallel strings. Raises ValueError on mismatch or duplicates"
        if len(chars_a) != len(chars_b):
            raise ValueError("chars_a and chars_b must be equal length")
        
        if len(set(chars_a)) != len(chars_a):
            raise ValueError("chars_a contains duplicate characters")
        
        if len(set(chars_b)) != len(chars_b):
            raise ValueError("chars_b contains duplicate characters")
        
        a_to_b = dict(zip(chars_a, chars_b))
        b_to_a = dict(zip(chars_b, chars_a))

        exclusive_a = frozenset(set(chars_a) - set(chars_b))
        exclusive_b = frozenset(set(chars_b) - set(chars_a))

        return LayoutMap(
            id=id,
            layout_ids=layout_ids,
            a_to_b=a_to_b,
            b_to_a=b_to_a,
            exclusive_a=exclusive_a,
            exclusive_b=exclusive_b
        )


    def layout_id_a(self) -> str:
        return self.layout_ids[0]


    def layout_id_b(self) -> str:
        return self.layout_ids[1]
