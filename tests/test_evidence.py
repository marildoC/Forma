# FORMA
"""Arithmetic checks for the aggregate evidence. No per-episode data is used."""

import json
import unittest
from pathlib import Path

SUMMARY = Path(__file__).resolve().parents[1] / "evidence" / "summary.json"


class ReportedMeans(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        record = json.loads(SUMMARY.read_text(encoding="utf-8"))
        local = record["local_reconstruction"]
        cls.models = {row["configuration"]: row for row in local["means"]}
        cls.cohorts = {row["cohort"]: row for row in local["paired_comparisons"]}

    def test_local_score_decomposition(self):
        for key, row in self.models.items():
            weighted = (
                0.30 * row["location"]
                + 0.50 * row["transfer"]
                + 0.20 * row["preservation"]
            )
            # Archived totals and component means were reduced separately.
            with self.subTest(configuration=key):
                self.assertAlmostEqual(row["overall"], weighted, delta=2e-7)

    def test_comparisons_preserve_the_same_denominator(self):
        pooled = self.cohorts["pooled"]
        parts = [self.cohorts[k] for k in ("earlier", "later")]
        for key in ("episodes", "families", "wins", "losses", "substitutions"):
            self.assertEqual(pooled[key], sum(r[key] for r in parts))
        for row in [pooled, *parts]:
            self.assertEqual(row["wins"] + row["losses"], row["episodes"])
            self.assertAlmostEqual(
                row["weighted_location_delta"] + row["weighted_image_delta"],
                row["analytical_minus_v2"], delta=2e-8,
            )
        for key in (
            "analytical_minus_v2", "integrated_minus_analytical", "center_crop_delta",
            "weighted_location_delta", "weighted_image_delta",
        ):
            weighted = sum(r["episodes"] * r[key] for r in parts) / pooled["episodes"]
            self.assertAlmostEqual(pooled[key], weighted, delta=2e-8)

    def test_renderer_contrast_is_at_fixed_location(self):
        base = self.models["V2"]
        analytical = self.models["V3 Analytical"]
        integrated = self.models["V3 Integrated"]
        pooled = self.cohorts["pooled"]
        self.assertEqual(integrated["location"], analytical["location"])
        self.assertAlmostEqual(
            analytical["overall"] - base["overall"],
            pooled["analytical_minus_v2"], delta=2e-7,
        )
        self.assertAlmostEqual(
            integrated["overall"] - analytical["overall"],
            pooled["integrated_minus_analytical"], delta=2e-7,
        )
