"""Check that the review-ownership study charges and grades each matched delivery."""

import json
from pathlib import Path
import random
import unittest


class DuplicateReviewStudyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        root = Path(__file__).resolve().parents[1]
        cls.result = json.loads((root / "docs/results.json").read_text())["claude_55_duplicate_review"]

    def test_matched_pairs_keep_their_review_obligations(self):
        rows = self.result["paired_workflows"]
        self.assertEqual(len(rows), 40)
        pairs = {}
        for row in rows:
            key = (row["case"], row["stratum"])
            arms = pairs.setdefault(key, set())
            self.assertNotIn(row["arm"], arms)
            arms.add(row["arm"])
            external = int(row["stratum"] != "owner")
            self.assertEqual(row["external_finishes"], external)
            self.assertEqual(row["stages"], 1 + external + int(row["elected"] is not None))
            reviewed = external or (row["assignment"] == "review" and row["elected"] == "claude-opus-5-5")
            self.assertEqual(row["required_review"], int(reviewed))
            self.assertEqual(row["accepted"], int(reviewed and row["behaviour_accepted"]))
        self.assertEqual(len(pairs), 20)
        self.assertTrue(all(arms == {"reverted", "released"} for arms in pairs.values()))

    def test_accounting_includes_children_finishers_and_failed_deliveries(self):
        result = self.result
        rows = result["paired_workflows"]
        for field, total in (("usd", "total_usd"), ("cold", "cold_usd"),
                             ("requests", "total_requests"), ("stages", "total_stages"),
                             ("tokens", "total_tokens")):
            self.assertAlmostEqual(sum(row[field] for row in rows), result[total])
            self.assertAlmostEqual(sum(row[field] for row in result["amounts_by_stage_role"]),
                                   result[total])
        for arm, summary in result["primary"].items():
            primary = [row for row in rows if row["arm"] == arm and row["stratum"] != "owner"]
            self.assertEqual(len(primary), 18)
            for field in ("usd", "cold", "accepted", "required_review", "extra_review", "stages"):
                self.assertAlmostEqual(sum(row[field] for row in primary), summary[field])

    def test_cost_interval_keeps_both_instructions_with_each_task(self):
        costs = {}
        for row in self.result["paired_workflows"]:
            if row["stratum"] == "owner":
                continue
            task = costs.setdefault(row["case"], {"reverted": 0, "released": 0})
            task[row["arm"]] += row["usd"]
        self.assertEqual(len(costs), 9)
        rng = random.Random(55201)
        ratios = []
        for _ in range(10_000):
            draw = rng.choices(sorted(costs), k=len(costs))
            ratios.append(sum(costs[t]["released"] for t in draw) /
                          sum(costs[t]["reverted"] for t in draw))
        ratios.sort()
        lo, hi = self.result["usd_ratio_ci95"]
        self.assertAlmostEqual(lo, ratios[249])
        self.assertAlmostEqual(hi, ratios[9749])
        self.assertEqual(self.result["promote"], all(self.result["criteria"].values()))
