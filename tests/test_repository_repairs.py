"""Audit the retained final comparison without launching a model or importing candidate code."""
import csv
from decimal import Decimal as D
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"


def rows(name):
    with (DOCS / name).open(newline="") as source:
        return list(csv.DictReader(source))


class RepositoryRepairs(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((DOCS / "results.json").read_text())
        cls.panel = cls.data["repository_repairs"]
        cls.jobs = rows("repair-workflows.csv")
        cls.stages = rows("repair-stages.csv")

    def test_same_six_bugs_and_review_rights(self):
        cases = self.panel["cases"]
        self.assertEqual(set(cases), {
            "Django 13315", "Django 13757", "Django 14667", "SymPy 17630",
            "youtube-dl 19", "youtube-dl 23",
        })
        self.assertEqual(len(cases), 6)
        self.assertEqual(len(self.jobs), 12)
        self.assertEqual(len({r["workflow"] for r in self.jobs}), 12)
        self.assertEqual(len(self.stages), 24)
        owners = {"Sol": "gpt-6.2-sol", "Luna": "gpt-6-luna"}
        for i, case in enumerate(cases):
            pair = sorted((r for r in self.jobs if r["case"] == case), key=lambda r: r["order"])
            self.assertEqual([r["order"] for r in pair], ["1", "2"])
            self.assertEqual([r["owner"] for r in pair], ["Luna", "Sol"] if i % 2 else ["Sol", "Luna"])
            for job in pair:
                stages = [s for s in self.stages if s["workflow"] == job["workflow"]]
                self.assertEqual([(s["role"], s["model"], s["effort"]) for s in stages],
                                 [("implement", owners[job["owner"]], "high"),
                                  ("review", owners["Sol"], "high")])
                self.assertTrue(all(s["valid"] in ("0", "1") for s in stages))
                self.assertEqual(stages[1]["valid"], "1")
                self.assertGreaterEqual(D(job["wall"]) + D("0.002"),
                                        sum(D(s["seconds"]) for s in stages))
                for key in ("credits", "cold"):
                    self.assertEqual(D(job[key]), sum(D(s[key]) for s in stages))

    def test_prices_and_subsets(self):
        rates = self.panel["rates_per_million_input_cached_output"]
        self.assertEqual(self.panel["rate_date"], "2026-12-17")
        total = 0
        for s in self.stages:
            a, b, c = [D(str(v)) for v in rates[s["model"]]]
            i, j, k, r = (int(s[key]) for key in ("input", "cached", "output", "reasoning"))
            self.assertTrue(0 <= j <= i and 0 <= r <= k)
            self.assertEqual(D(s["credits"]), ((i - j) * a + j * b + k * c) / 1000000)
            self.assertEqual(D(s["cold"]), (i * a + k * c) / 1000000)
            total += i + k
        self.assertEqual(total, self.panel["tokens"])
        component = self.data["retained_tokens"]["components"]["repository_repairs"]
        self.assertEqual(component, total + self.panel["other_metered_tokens"])

    def test_pass_requires_both_checks_at_the_same_stage(self):
        for r in self.jobs:
            for key in ("first_suite", "first_probe", "first", "review_edit",
                        "final_suite", "final_probe", "accepted"):
                self.assertIn(r[key], ("0", "1"))
            for stage, score in (("first", "first"), ("final", "accepted")):
                self.assertEqual(int(r[score]), int(r[stage + "_suite"]) * int(r[stage + "_probe"]))
            if not int(r["review_edit"]):
                for check in ("_suite", "_probe"):
                    self.assertEqual(r["first" + check], r["final" + check])
        for owner in ("Sol", "Luna"):
            jobs = [r for r in self.jobs if r["owner"] == owner]
            arm = self.panel[owner]
            for key in ("credits", "cold", "wall", "first", "accepted", "review_edit"):
                self.assertEqual(sum(D(r[key]) for r in jobs), D(str(arm[key])))
            self.assertEqual(arm["rescued"], sum(r["accepted"] > r["first"] for r in jobs))
            self.assertEqual(arm["lost"], sum(r["accepted"] < r["first"] for r in jobs))
            for role in ("implement", "review"):
                stages = [s for s in self.stages if s["role"] == role
                          and s["workflow"] in {j["workflow"] for j in jobs}]
                for key in ("inspections", "credits", "seconds"):
                    self.assertEqual(sum(D(s[key]) for s in stages), D(str(arm[role][key])))

    def test_decision_and_sensitivity_keep_each_pair_together(self):
        luna, sol = self.panel["Luna"], self.panel["Sol"]
        for key in ("credits", "cold", "wall"):
            values = {(r["owner"], r["case"]): float(r[key]) for r in self.jobs}
            summary = self.panel["sensitivity"][key]
            paired = [(values["Luna", c], values["Sol", c]) for c in self.panel["cases"]]
            self.assertEqual(summary["lower_pairs"], sum(x < y for x, y in paired))
            self.assertAlmostEqual(summary["ratio"], luna[key] / sol[key])
            ratios = [(luna[key] - x) / (sol[key] - y) for x, y in paired]
            self.assertAlmostEqual(summary["omit_one_range"][0], min(ratios))
            self.assertAlmostEqual(summary["omit_one_range"][1], max(ratios))
        qualified = (luna["accepted"] == len(self.panel["cases"])
                     and luna["credits"] < sol["credits"] and luna["cold"] < sol["cold"]
                     and luna["wall"] <= sol["wall"])
        self.assertEqual(self.panel["candidate_qualified"], qualified)

    def test_headlines_and_disputed_case_retain_the_frozen_grade(self):
        readme = (ROOT / "README.md").read_text()
        report = (DOCS / "repository-repairs.md").read_text()
        for key in ("credits", "wall"):
            reduction = 100 * (1 - self.panel["sensitivity"][key]["ratio"])
            for doc in (readme, report):
                self.assertIn(f"{reduction:.1f}%", doc)
        for owner in ("Sol", "Luna"):
            self.assertIn(f'{self.panel[owner]["credits"]:.3f}', readme)
            self.assertIn(f'{self.panel[owner]["wall"]:.1f} s', readme)
        diagnostic = self.panel["secondary_check"]
        self.assertFalse(diagnostic["affects_grade"])
        self.assertFalse(diagnostic["issue_expectation"]["reference"])
        for owner in ("Sol", "Luna"):
            self.assertEqual(diagnostic["issue_expectation"][owner], [True, True])
            misses = [r["case"] for r in self.jobs if r["owner"] == owner and not int(r["accepted"])]
            self.assertEqual(misses, [diagnostic["case"]])
