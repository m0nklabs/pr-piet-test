"""Probe-bestand voor de fork-sync e2e-test."""

def add(a: int, b: int) -> int:
    return a + b


def divide(a: float, b: float) -> float:
    # Bewust zonder nul-check: hier hoort de reviewer een bevinding te maken.
    return a / b
