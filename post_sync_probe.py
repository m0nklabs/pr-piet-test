"""Probe file for the post-sync PR-Piet stack check."""


def scale(values: list[int], factor: int) -> list[int]:
    """Return every value multiplied by factor."""
    return [value * factor for value in values]
