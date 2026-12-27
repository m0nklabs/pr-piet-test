"""Sandbox module for the stale-block dismissal E2E (pr-piet#34)."""

import subprocess


def run_shell(command: str) -> str:
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    return result.stdout


def average(values: list[int]) -> float:
    return sum(values) / len(values)
