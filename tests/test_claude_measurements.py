"""Verify the public Claude figures against their accounting scope."""

import json
from pathlib import Path
import random
import unittest
import xml.etree.ElementTree as ET


ROOT = Path(__file__).resolve().parents[1]


class ClaudeMeasurementTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        results = json.loads((ROOT / "docs/results.json").read_text())
        cls.study = results["claude_55_december_2026"]

    def test_programme_cost_includes_every_started_arm(self):
        programme = self.study["accounting"]["programme"]
        arms = self.study["all_started_stage_cost_by_arm_including_partial"].values()
        for field in ("stages", "requests", "tokens"):
            self.assertEqual(sum(arm[field] for arm in arms), programme[field])
        for field in ("usd", "cold"):
            self.assertAlmostEqual(sum(arm[field] for arm in arms), programme[field])
        totals = ("uncached", "write5m", "write1h", "read", "output")
        self.assertEqual(sum(programme[key] for key in totals), programme["tokens"])

    def test_price_bands_reproduce_the_estimates(self):
        rates = self.study["standard_usd_per_million_input_output_write5m_write1h_read"]
        bands = self.study["programme_by_price_band"]
        for name, row in bands.items():
            base, output, write_5m, write_1h, read = rates[name]
            prompt = row["uncached"] + row["write5m"] + row["write1h"] + row["read"]
            observed = (row["uncached"] * base + row["write5m"] * write_5m +
                        row["write1h"] * write_1h + row["read"] * read +
                        row["output"] * output) / 1_000_000
            cold = (prompt * base + row["output"] * output) / 1_000_000
            self.assertAlmostEqual(row["usd"], observed)
            self.assertAlmostEqual(row["cold"], cold)
        programme = self.study["accounting"]["programme"]
        for field in ("requests", "tokens", "usd", "cold"):
            self.assertAlmostEqual(sum(row[field] for row in bands.values()), programme[field])

    def test_comparison_uses_only_balanced_blocks(self):
        blocks = self.study["complete_blocks"]
        for arm in self.study["matched_routes"].values():
            self.assertEqual(arm["n"], blocks)
            self.assertLessEqual(arm["accepted"], blocks)
        self.assertLessEqual(blocks * 4, self.study["complete_primary_workflows"])
        self.assertLessEqual(self.study["complete_primary_workflows"], 108)
        self.assertEqual(self.study["primary_panel_complete"], blocks == 27)

    def test_acceptance_and_finishing_match_individual_workflows(self):
        blocks = self.study["paired_block_results"]
        for arm, totals in self.study["matched_routes"].items():
            rows = [block["arms"][arm] for block in blocks]
            for field in ("accepted", "owner_accepted", "required_finishes", "triggered_repairs"):
                self.assertEqual(sum(row[field] for row in rows), totals[field])
            self.assertEqual(totals["fresh_finishes"],
                             totals["required_finishes"] + totals["triggered_repairs"])
            for block, row in zip(blocks, rows):
                self.assertEqual(bool(row["required_finishes"]), block["independent_finish"])
                self.assertEqual(bool(row["finish"]),
                                 bool(row["required_finishes"] or row["triggered_repairs"]))
            if totals["accepted"]:
                cost = self.study["estimated_cost_per_accepted_delivery"][arm]
                self.assertAlmostEqual(cost, sum(row["usd"] for row in rows) / totals["accepted"])

    def test_effort_figure_matches_whole_workflow_costs(self):
        svg = ET.parse(ROOT / "assets/claude-thinking-effort.svg").getroot()
        labels = [node.text for node in svg.findall("{http://www.w3.org/2000/svg}text")]
        rows = [
            row for case in self.study["matched_effort"].values()
            for levels in case.values() for row in levels.values() if row["n"]
        ]
        self.assertEqual(sum(row["n"] for row in rows), self.study["complete_effort_workflows"])
        for row in rows:
            self.assertIn(f"${row['usd']:.5f}", labels)
            self.assertIn(f"{row['accepted']}/{row['n']}", labels)
            self.assertLessEqual(row["owner_usd"], row["usd"])

    def test_paired_interval_resamples_whole_tasks(self):
        interval = self.study["observed_paired_cluster_ratio_interval"]
        if self.study["complete_blocks"] < 27:
            self.assertIsNone(interval)
            self.assertFalse(self.study["meets_promotion_criteria"])
            return
        totals = {}
        for block in self.study["paired_block_results"]:
            task = totals.setdefault(block["task"], {"policy": 0.0, "opus": 0.0})
            for arm in task:
                task[arm] += block["arms"][arm]["usd"]
        self.assertEqual(len(totals), 9)
        generator = random.Random(55201)
        tasks = sorted(totals)
        ratios = []
        for _ in range(10_000):
            sample = generator.choices(tasks, k=len(tasks))
            routed = sum(totals[name]["policy"] for name in sample)
            direct = sum(totals[name]["opus"] for name in sample)
            ratios.append(routed / direct)
        ratios.sort()
        self.assertAlmostEqual(interval[0], ratios[249])
        self.assertAlmostEqual(interval[1], ratios[9749])
