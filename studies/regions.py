# FORMA
"""Geometry and output checks adapted from FORMA's evaluation code.

Masks use [row, column] indexing. Points use (x, y) in pixel coordinates.
These functions evaluate supplied arrays. They never estimate the edit domain.
"""

from dataclasses import dataclass

import numpy as np
from numpy.typing import NDArray

Mask = NDArray[np.bool_]
RGB = NDArray[np.uint8]


def _region(value: Mask) -> Mask:
    region = np.asarray(value)
    if region.ndim != 2 or region.dtype != np.bool_:
        raise ValueError("A region must be a two-dimensional boolean array")
    if not region.any():
        raise ValueError("An empty region has no target")
    return region


def centroid(mask: Mask) -> tuple[float, float]:
    """The center of mass need not lie on a foreground pixel."""
    rows, cols = np.nonzero(_region(mask))
    return float(cols.mean()), float(rows.mean())


def dice(left: Mask, right: Mask) -> float:
    """Compare two candidate extents without raster broadcasting."""
    a, b = _region(left), _region(right)
    if a.shape != b.shape:
        raise ValueError("Region sizes differ")
    return 2.0 * np.count_nonzero(a & b) / (np.count_nonzero(a) + np.count_nonzero(b))


@dataclass(frozen=True)
class ExteriorAudit:
    protected_pixels: int
    changed_inside: int
    changed_outside: int

    @property
    def exterior_preserved(self) -> bool:
        """A full-frame mask provides no positive evidence of preservation."""
        return self.protected_pixels > 0 and self.changed_outside == 0


def audit_exterior(before: RGB, after: RGB, support: Mask) -> ExteriorAudit:
    """Count pixels exactly once, even when several channels differ.

    The caller supplies the permissible support. Deriving it from the changed
    pixels would make every edited image pass the exterior check.
    """
    allowed = _region(support)
    a, b = np.asarray(before), np.asarray(after)
    if a.shape != allowed.shape + (3,) or b.shape != a.shape:
        raise ValueError("Expected aligned RGB images and support")
    if a.dtype != np.uint8 or b.dtype != np.uint8:
        raise ValueError("Audit the delivered 8-bit RGB pixels")

    changed = np.any(a != b, axis=-1)
    return ExteriorAudit(
        protected_pixels=int(np.count_nonzero(~allowed)),
        changed_inside=int(np.count_nonzero(changed & allowed)),
        changed_outside=int(np.count_nonzero(changed & ~allowed)),
    )
