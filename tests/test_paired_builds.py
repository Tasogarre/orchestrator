"""Reconstruct the final paired builds from the public stage and workflow rows."""
from collections import Counter, defaultdict
import csv
import json
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"


def records(name):
    with (DOCS / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


class PairedBuildTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((DOCS / "results.json").read_text())
        cls.study = cls.data["paired_builds"]
        cls.jobs = records("build-workflows.csv")
        cls.stages = defaultdict(list)
        for row in records("build-stages.csv"):
            cls.stages[row["workflow"]].append(row)

    def test_one_pair_per_case_with_alternating_order(self):
        self.assertEqual(len(self.jobs), 12)
        self.assertEqual([j["workflow"] for j in self.jobs], [str(i) for i in range(1, 13)])
        self.assertEqual(set(self.stages), {j["workflow"] for j in self.jobs})
        self.assertEqual(len({j["case"] for j in self.jobs}), 6)
        text = (DOCS / "testing.md").read_text()
        for i in range(0, 12, 2):
            a, b = self.jobs[i:i + 2]
            self.assertEqual(a["case"], b["case"])
            self.assertIn(a["case"], text)
            expected = ["Sol", "Luna"] if i % 4 == 0 else ["Luna", "Sol"]
            self.assertEqual([a["owner"], b["owner"]], expected)

    def test_reprice_both_complete_routes(self):
        rates = self.data["owner_study"]["rates_per_million_input_cached_output"]
        by_case = defaultdict(dict)
        totals = {"Sol": Counter(), "Luna": Counter()}
        for job in self.jobs:
            owner = job["owner"]
            stages = self.stages[job["workflow"]]
            self.assertCountEqual([s["role"] for s in stages], ["owner", "finish"])
            counts = Counter(wall=float(job["wall"]))
            for field in ("first", "accepted", "format_owner", "format_finish"):
                self.assertIn(job[field], ("0", "1"))
            for stage in stages:
                candidate = stage["role"] == "owner" and owner == "Luna"
                expected = ("gpt-6-luna", "low") if candidate else ("gpt-6.2-sol", "high")
                self.assertEqual((stage["model"], stage["effort"]), expected)
                i, c, o = (int(stage[k]) for k in ("input", "cached", "output"))
                self.assertTrue(0 <= c <= i and 0 <= int(stage["reasoning"]) <= o)
                self.assertGreater(int(stage["requests"]), 0)
                self.assertGreater(float(stage["seconds"]), 0)
                a, b, z = rates[stage["model"]]
                counts.update(tokens=i + o, seconds=float(stage["seconds"]),
                              credits=((i - c) * a + c * b + o * z) / 1e6,
                              cold=(i * a + o * z) / 1e6)
            self.assertLessEqual(counts["seconds"], counts["wall"] + 0.001)
            counts.update(first=int(job["first"]), accepted=int(job["accepted"]))
            by_case[job["case"]][owner] = counts
            totals[owner].update(counts)
        for arm, actual in totals.items():
            for key in ("first", "accepted", "credits", "cold", "tokens", "wall"):
                self.assertAlmostEqual(actual[key], self.study[arm][key])
            self.assertEqual(actual["accepted"], 6)
        for key in ("credits", "cold", "wall"):
            ratio = totals["Luna"][key] / totals["Sol"][key]
            published = self.study[key + "_ratio"]
            self.assertAlmostEqual(published["value"], ratio, places=6)
            wins = sum(r["Luna"][key] < r["Sol"][key] for r in by_case.values())
            self.assertEqual(published["lower_pairs"], wins)
            self.assertLessEqual(published["lower"], ratio)
            self.assertGreaterEqual(published["upper"], ratio)
        self.assertEqual(self.study["effort"], "low")
        self.assertEqual((totals["Sol"]["first"], totals["Luna"]["first"]), (6, 5))
        self.assertEqual([j["case"] for j in self.jobs if j["first"] == "0"], ["Balance checks"])
        self.assertLess(totals["Luna"]["credits"], totals["Sol"]["credits"])
        self.assertLessEqual(totals["Luna"]["wall"], totals["Sol"]["wall"])

    def test_headlines_include_the_slow_pair_and_disclose_its_effect(self):
        readme = (ROOT / "README.md").read_text()
        for field in ("credits", "wall"):
            ratio = self.study[field + "_ratio"]
            self.assertEqual(ratio["lower_pairs"], 6)
            self.assertIn(f'{100 * (1 - ratio["value"]):.1f}%', readme)
        for owner in ("Sol", "Luna"):
            total = self.study[owner]
            self.assertIn(f'{total["credits"]:.3f}', readme)
            self.assertIn(f'{total["wall"]:.1f} s', readme)
        times = {name: sum(float(r["wall"]) for r in self.jobs
                           if r["owner"] == name and r["case"] != "Repeat orders")
                 for name in ("Sol", "Luna")}
        self.assertIn(f'{100 * (1 - times["Luna"] / times["Sol"]):.1f}%', readme)

    def test_retained_subtotal_uses_distinct_programmes(self):
        data = self.data
        ledger = data["retained_tokens"]
        parts = ledger["components"]
        self.assertEqual(parts["september"], data["research_and_testing"]["total_tokens"])
        self.assertEqual(parts["codex_december"],
                         9837945 + 6727498 + data["december_2026"]["programme"]["total_tokens"])
        self.assertEqual(parts["claude_december"],
                         data["claude_55_december_2026"]["accounting"]["programme"]["tokens"])
        self.assertEqual(parts["review_ownership"], data["claude_55_duplicate_review"]["total_tokens"])
        def stage_tokens(name):
            return sum(int(s["input"]) + int(s["output"]) for s in records(name))

        self.assertEqual(parts["owner_comparisons"], stage_tokens("owner-stages.csv") + 40163)
        published = stage_tokens("guardrail-stages.csv") + stage_tokens("build-stages.csv")
        self.assertEqual(parts["routing_evaluation"], published + 384890)
        self.assertEqual(ledger["total"], sum(parts.values()))
        for name in ("README.md", "docs/testing.md"):
            self.assertIn(f'{ledger["total"]:,}', (ROOT / name).read_text())
