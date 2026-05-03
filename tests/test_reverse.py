"""Tests for reverse utilities."""

import pytest

from src.reverse import reverse_text


def test_reverse_text_regular_word() -> None:
    """It reverses a typical word."""
    assert reverse_text("reverse") == "esrever"


def test_reverse_text_sentence_with_spaces() -> None:
    """It preserves spaces while reversing the full text."""
    assert reverse_text("hello world") == "dlrow olleh"


def test_reverse_text_empty_string() -> None:
    """It returns an empty string unchanged."""
    assert reverse_text("") == ""


def test_reverse_text_rejects_non_string_input() -> None:
    """It raises a clear error for non-string input."""
    with pytest.raises(TypeError, match="value must be a string"):
        reverse_text(123)  # type: ignore[arg-type]
