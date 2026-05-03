"""Utility functions for reversing text."""


def reverse_text(value: str) -> str:
    """Return the input text in reverse order.

    Args:
        value: The text to reverse.

    Returns:
        The reversed text.

    Raises:
        TypeError: If ``value`` is not a string.
    """
    if not isinstance(value, str):
        raise TypeError("value must be a string")
    return value[::-1]
