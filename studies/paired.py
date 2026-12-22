# FORMA
"""Paired score comparisons that retain the dependence within subject families."""

from dataclasses import dataclass

import numpy as np
from numpy.typing import ArrayLike


@dataclass(frozen=True)
class Comparison:
    episodes: int
    families: int
    delta: float
    family_range: tuple[float, float]
    leave_one_family_out: tuple[float, float]


def compare(
    reference: ArrayLike,
    candidate: ArrayLike,
    families: ArrayLike,
    *,
    draws: int = 10_000,
    seed: int = 35_872,
) -> Comparison:
    """Resample whole families while preserving the weight of each episode.

    Inputs are aligned by episode. Family labels must be integer identifiers or
    strings. The returned intervals describe sensitivity to the sampled families.
    They do not account for model selection on the same population.
    """
    a = np.asarray(reference, dtype=np.float64)
    b = np.asarray(candidate, dtype=np.float64)
    labels = np.asarray(families)
    if a.ndim != 1 or a.shape != b.shape or labels.shape != a.shape:
        raise ValueError("Expected three aligned one-dimensional arrays")
    if not (np.isfinite(a).all() and np.isfinite(b).all()):
        raise ValueError("Missing or non-finite scores must be resolved explicitly")
    if labels.dtype.kind not in "iuU" or draws < 2:
        raise ValueError("Use integer or string labels and at least two draws")

    groups, index = np.unique(labels, return_inverse=True)
    count = len(groups)
    if count < 2:
        raise ValueError("At least two independent families are required")

    delta = b - a
    totals = np.bincount(index, weights=delta)
    sizes = np.bincount(index)
    omitted = (delta.sum() - totals) / (delta.size - sizes)

    # Every sampled occurrence of a family brings all of its episodes with it.
    rng = np.random.default_rng(seed)
    weights = rng.multinomial(count, np.full(count, 1 / count), size=draws)
    samples = (weights @ totals) / (weights @ sizes)
    low, high = np.quantile(samples, [0.025, 0.975])

    return Comparison(
        episodes=len(a),
        families=count,
        delta=float(delta.mean()),
        family_range=(float(low), float(high)),
        leave_one_family_out=(float(omitted.min()), float(omitted.max())),
    )
