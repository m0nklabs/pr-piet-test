"""Probe for the /review command forms."""

def clamp(value: int, low: int, high: int) -> int:
    return max(low, min(value, high))
