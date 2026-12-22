# FORMA
"""One measurement from FORMA's local reconstruction of the CH2 score.

Inputs are displacement vectors in a shared embedding space. The caller has
already obtained the embeddings. This module has no image or model dependency.
"""

import numpy as np
from numpy.typing import ArrayLike


def transfer_alignment(demonstrated: ArrayLike, realized: ArrayLike) -> float:
    """Measure directional agreement with a penalty for an undersized change.

    A positive scale factor below one reduces the score of a collinear change.
    A larger change earns no extra credit. Either negligible vector scores zero.
    """
    a = np.asarray(demonstrated, dtype=np.float64)
    b = np.asarray(realized, dtype=np.float64)
    if a.ndim != 1 or a.size == 0 or a.shape != b.shape:
        raise ValueError("Expected two nonempty vectors of equal length")
    if not (np.isfinite(a).all() and np.isfinite(b).all()):
        raise ValueError("Embedding changes must be finite")

    source_length = np.linalg.norm(a)
    target_length = np.linalg.norm(b)
    if min(source_length, target_length) <= 1e-6:
        return 0.0

    # Equivalent to positive cosine times min(1, target_length / source_length).
    scaled_dot = (a @ b) / (source_length * max(source_length, target_length))
    return float(np.clip(scaled_dot, 0.0, 1.0))
