"""Percentile helpers for small numeric samples."""

from __future__ import annotations

from collections.abc import Sequence


def percentile(values: Sequence[float], p: float) -> float:
    """Return the p-th percentile by linear interpolation.

    p is inclusive: 0 returns the smallest value and 100 the largest.
    """
    if not values:
        raise ValueError("values must not be empty")
    if not 0 <= p <= 100:
        raise ValueError("p must be between 0 and 100")

    ordered = sorted(values)
    if len(ordered) == 1:
        return ordered[0]

    rank = (len(ordered) - 1) * p / 100
    lower = int(rank)
    upper = min(lower + 1, len(ordered) - 1)
    weight = rank - lower
    return ordered[lower] * (1 - weight) + ordered[upper] * weight


def median(values: Sequence[float]) -> float:
    """Return the median of the sample."""
    return percentile(values, 50)


def percentile_band(values: Sequence[float], p: float) -> tuple[float, float]:
    """Return the symmetric band (p, 100 - p) for p in [0, 50]."""
    if not 0 <= p <= 50:
        raise ValueError("p must be between 0 and 50")
    return percentile(values, p), percentile(values, 100 - p)
