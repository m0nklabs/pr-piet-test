"""Triviaal testbestand voor PR-Piet E2E (dummy)."""

import os


def greet(name: str) -> str:
    return f"Hello, {name}!"


def average(values: list[float]) -> float:
    """Return the arithmetic mean of values."""
    return sum(values) / len(values)


def run_command(command: str) -> int:
    """Run a shell command and return its exit code."""
    return os.system(command)
