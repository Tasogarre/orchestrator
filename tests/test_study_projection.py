"""Check the public December aggregates without private fixtures or live models."""

import json
from pathlib import Path
import unittest
import xml.etree.ElementTree as ET


ROOT = Path(__file__).resolve().parents[1]


class SubscriptionStudyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.study = json.loads((ROOT / "docs/results.json").read_text())["december_2026"]

    def test_direct_costs_reconcile_to_the_frozen_rates(self):
        ids = {"luna": "gpt-6-luna", "terra": "gpt-6.1-terra", "sol": "gpt-6.2-sol"}
        for section in ("direct_coding", "direct_repository", "visual", "explicit_probe_selected_rerun"):
            for arm, row in self.study[section].items():
                a, b, c = self.study["rates_input_cached_output"][ids[arm]]
                with self.subTest(section=section, arm=arm):
                    self.assertEqual(row["input"] + row["output"], row["total_tokens"])
                    self.assertLessEqual(row["cached_input"], row["input"])
                    observed = ((row["input"] - row["cached_input"]) * a +
                                row["cached_input"] * b + row["output"] * c) / 1_000_000
                    cold = (row["input"] * a + row["output"] * c) / 1_000_000
                    self.assertAlmostEqual(row["credits"], observed, places=6)
                    self.assertAlmostEqual(row["cold_credits"], cold, places=6)
                    self.assertLessEqual(row["accepted"], row["attempted"])

    def test_matched_delivery_counts_and_campaign_scope(self):
        study = self.study
        for arm, direct in study["direct_coding"].items():
            follow = study["conditional_repair_replay"][arm]
            self.assertEqual(direct["attempted"], 6)
            self.assertEqual(direct["hidden_examples"], 790)
            self.assertEqual(follow["stages"], direct["stages"] + follow["fresh_repairs"])
            self.assertEqual(follow["attempted"], direct["attempted"])
            self.assertEqual(study["equal_finish_repository"][arm]["stages"], 2)
        for pair in study["policy_pairs"].values():
            self.assertEqual(set(pair), {"current", "candidate"})
            for row in pair.values():
                self.assertEqual(row["attempted"], 1)
                self.assertGreaterEqual(row["stages"], 1)
        prog = study["programme"]
        self.assertEqual(sum(prog["stages_by_model"].values()), prog["stages"] + prog["unknown_usage_stages"])
        self.assertEqual(prog["total_tokens"], prog["input"] + prog["output"])

    def test_chart_uses_the_same_cost_and_acceptance_figures(self):
        chart = ET.parse(ROOT / "assets/december-coding.svg").getroot()
        ns = "{http://www.w3.org/2000/svg}"
        labels = [e.text for e in chart.iter(ns + "text")]
        for section in ("direct_coding", "conditional_repair_replay"):
            for row in self.study[section].values():
                self.assertIn(f"{row['credits']:.3f}", labels)
                self.assertIn(f"{row['accepted']} / {row['attempted']}", labels)
        self.assertIsNotNone(chart.find(ns + "desc"))
