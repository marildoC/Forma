# FORMA
"""Small cases where the statistical unit changes the conclusion."""

import unittest

import numpy as np

from studies.paired import compare


class PairedEvidence(unittest.TestCase):
    def test_equal_episode_and_equal_family_weighting_can_disagree(self):
        # A family with three gains outweighs one larger loss by episode.
        # Giving every family one vote would reverse the sign.
        base = np.full(4, 0.5)
        new = [0.6, 0.6, 0.6, 0.3]
        result = compare(base, new, ["a", "a", "a", "b"])
        self.assertAlmostEqual(result.delta, 0.025)
        self.assertEqual((result.episodes, result.families), (4, 2))
        np.testing.assert_allclose(result.leave_one_family_out, [-0.2, 0.1])
        np.testing.assert_allclose(result.family_range, [-0.2, 0.1])

    def test_within_family_changes_cancel_in_every_draw(self):
        base = [0.5, 0.5, 0.5, 0.5]
        new = [0.0, 1.0, 0.75, 0.25]
        result = compare(base, new, [1, 1, 2, 2])
        self.assertEqual(result.family_range, (0.0, 0.0))

    def test_missing_data_and_insufficient_groups_are_explicit_errors(self):
        for scores, families in [
            ([0.1], [1, 2]), ([0.1, np.nan], [1, 2]),
            ([0.1, 0.1], [1, 1]), ([0.1, 0.1], [1, None]),
        ]:
            with self.subTest(families=families), self.assertRaises(ValueError):
                compare([0.0, 0.0], scores, families)
