"""Sandbox module for the stale-block dismissal E2E (pr-piet#34)."""

import subprocess


def run_shell(argv: list[str], timeout: float = 30.0) -> str:
    """Run a command given as an argv list (no shell), failing loudly."""
    result = subprocess.run(
        argv, check=True, capture_output=True, text=True, timeout=timeout
    )
    return result.stdout


def average(values: list[int]) -> float:
    """Mean of the values; an empty list is a caller error."""
    if not values:
        raise ValueError("average() of an empty list")
    return sum(values) / len(values)
