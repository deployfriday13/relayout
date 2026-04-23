from __future__ import annotations
import relayout


def test_fix_en_to_ru() -> None:
    assert relayout.fix("ghbdtn") == "привет"


def test_fix_ru_to_en() -> None:
    assert relayout.fix("привет") == "ghbdtn"


def test_fix_neutral_text_unchanged() -> None:
    assert relayout.fix("123 456") == "123 456"


def test_fix_empty_string() -> None:
    assert relayout.fix("") == ""


def test_detect_en_text() -> None:
    assert relayout.detect("ghbdtn") == "en"


def test_detect_ru_text() -> None:
    assert relayout.detect("привет") == "ru"


def test_detect_neutral_returns_none() -> None:
    assert relayout.detect("123 456") is None


def test_convert_en_to_ru() -> None:
    assert relayout.convert("ghbdtn", "en") == "привет"


def test_convert_ru_to_en() -> None:
    assert relayout.convert("привет", "ru") == "ghbdtn"
