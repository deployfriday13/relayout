from __future__ import annotations
from relayout._detector import FrequencyDetector
from relayout._models import LayoutMap


def test_all_a_chars_returns_a_side(test_layout: LayoutMap) -> None:
    detector = FrequencyDetector()
    assert detector.detect("qwerty", test_layout) == "a_side"


def test_all_b_chars_returns_b_side(test_layout: LayoutMap) -> None:
    detector = FrequencyDetector()
    assert detector.detect("йцукен", test_layout) == "b_side"


def test_majority_a_returns_a_side(test_layout: LayoutMap) -> None:
    detector = FrequencyDetector()
    assert detector.detect("qqqй", test_layout) == "a_side"


def test_majority_b_returns_b_side(test_layout: LayoutMap) -> None:
    detector = FrequencyDetector()
    assert detector.detect("йййq", test_layout) == "b_side"


def test_neutral_text_returns_none(test_layout: LayoutMap) -> None:
    detector = FrequencyDetector()
    assert detector.detect("123 !@#", test_layout) is None


def test_empty_string_returns_none(test_layout: LayoutMap) -> None:
    detector = FrequencyDetector()
    assert detector.detect("", test_layout) is None


def test_min_evidence_respected(test_layout: LayoutMap) -> None:
    detector = FrequencyDetector(min_evidence=3)
    assert detector.detect("qq", test_layout) is None
