"""Small arithmetic helpers used by the demo tests."""

from __future__ import annotations


def add(a: float, b: float) -> float:
    """Return the sum of two numbers."""
    return a + b


def multiply(a: float, b: float) -> float:
    """Return the product of two numbers."""
    return a * b


def is_even(n: int) -> bool:
    """Return True when n is even."""
    return n % 2 == 0


def clamp(value: float, low: float, high: float) -> float:
    """Clamp value into the closed interval [low, high]."""
    if low > high:
        raise ValueError("low must not exceed high")
    return max(low, min(high, value))


def mean(values: list[float]) -> float:
    """Return the arithmetic mean of a non-empty sample."""
    if not values:
        raise ValueError("values must not be empty")
    return sum(values) / len(values)
