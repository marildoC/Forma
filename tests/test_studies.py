# FORMA
"""Synthetic counterexamples for the published measurements."""

import unittest

import numpy as np

from studies.regions import audit_exterior, centroid, dice
from studies.transfer import transfer_alignment


class SpatialEvidence(unittest.TestCase):
    def test_exact_location_can_coexist_with_disjoint_masks(self):
        # The two handles of a pot and a patch on its body share a center.
        handles = np.zeros((7, 11), dtype=bool)
        handles[1:4, [1, 9]] = True
        patch = np.zeros_like(handles)
        patch[1:4, 4:7] = True
        self.assertEqual(centroid(handles), (5.0, 2.0))
        self.assertEqual(centroid(handles), centroid(patch))
        self.assertFalse(handles[2, 5])
        self.assertEqual(dice(handles, patch), 0.0)

    def test_preserving_the_exterior_does_not_validate_the_support(self):
        subject = np.zeros((6, 8), dtype=bool)
        subject[1:5, 2:5] = True
        declared = subject.copy()
        declared[1:5, 5] = True
        original = np.zeros((6, 8, 3), dtype=np.uint8)
        edited = original.copy()
        edited[2, 5] = (13, 144, 178)

        wide = audit_exterior(original, edited, declared)
        narrow = audit_exterior(original, edited, subject)
        self.assertTrue(wide.exterior_preserved)
        self.assertEqual(wide.protected_pixels, 32)
        self.assertEqual(wide.changed_inside, 1)
        self.assertFalse(narrow.exterior_preserved)
        self.assertEqual(narrow.changed_outside, 1)

    def test_one_level_in_one_channel_is_a_change(self):
        original = np.zeros((2, 3, 3), dtype=np.uint8)
        edited = original.copy()
        edited[0, 0, 2] = 1
        region = np.array([[False, True, False], [False, True, False]])
        audit = audit_exterior(original, edited, region)
        self.assertEqual(audit.changed_outside, 1)
        self.assertEqual(audit.changed_inside, 0)

    def test_an_empty_exterior_cannot_demonstrate_preservation(self):
        image = np.zeros((3, 5, 3), dtype=np.uint8)
        full = np.ones((3, 5), dtype=bool)
        result = audit_exterior(image, image, full)
        self.assertEqual(result.protected_pixels, 0)
        self.assertFalse(result.exterior_preserved)

    def test_reject_broadcasts_empty_masks_and_implicit_conversion(self):
        ok = np.ones((2, 3), dtype=bool)
        image = np.zeros((2, 3, 3), dtype=np.uint8)
        with self.assertRaises(ValueError):
            dice(ok, ok[:1])
        with self.assertRaises(ValueError):
            centroid(~ok)
        with self.assertRaises(ValueError):
            centroid(ok.astype(np.uint8))
        with self.assertRaises(ValueError):
            audit_exterior(image, image.astype(float), ok)
        with self.assertRaises(ValueError):
            audit_exterior(image, image[:1], ok)


class TransferEvidence(unittest.TestCase):
    def test_direction_and_size_are_distinct(self):
        for realized, score in [
            ([0, 0], 0.0), ([-2, 0], 0.0), ([0, 2], 0.0),
            ([1, 0], 0.5), ([2, 0], 1.0), ([6, 0], 1.0), ([3, 4], 0.6),
        ]:
            with self.subTest(realized=realized):
                self.assertAlmostEqual(transfer_alignment([2, 0], realized), score)

    def test_scale_asymmetry(self):
        self.assertEqual(transfer_alignment([4, 0], [1, 0]), 0.25)
        self.assertEqual(transfer_alignment([1, 0], [4, 0]), 1.0)
        self.assertEqual(transfer_alignment([0, 0], [4, 0]), 0.0)

    def test_invalid_inputs(self):
        for bad in ([], [1], [[1, 2]], [1, np.nan], [1, np.inf]):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                transfer_alignment([1, 2], bad)
