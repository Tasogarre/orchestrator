"""Reprice the published deliveries and test the sampling and review boundaries offline."""

import csv
from decimal import Decimal as D
import json
from pathlib import Path
import statistics
import unittest


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
SOL = "gpt-6.2-sol"
LUNA = "gpt-6-luna"
FAMILIES = {"diagnosis", "regressions", "adapters", "features", "control"}


def rows(name):
    with (DOCS / f"expanded-{name}.csv").open(newline="") as stream:
        return list(csv.DictReader(stream))


class ExpandedEvidence(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((DOCS / "results.json").read_text())
        cls.panel = cls.data["expanded_workloads"]
        cls.jobs = rows("workflows")
        cls.stages = rows("stages")

    def test_order_identity_and_review(self):
        self.assertEqual([int(j["workflow"]) for j in self.jobs], list(range(1, 71)))
        original = {}
        for index in range(0, 70, 2):
            a, b = self.jobs[index:index + 2]
            case = a["case"]
            self.assertEqual((a["case"], a["group"]), (b["case"], b["group"]))
            self.assertEqual({a["arm"], b["arm"]}, {"direct", "selected"})
            for job in (a, b):
                self.assertEqual(job["phase"], "primary" if index < 60 else "repeat")
                self.assertEqual(job["review"], "0" if case == "noreview" else "1")
                switch = job["arm"] == "selected" and job["group"] != "control"
                self.assertEqual(job["model"], LUNA if switch else SOL)
                for field in ("first", "accepted", "edited", "first_visible", "final_visible"):
                    self.assertIn(job[field], {"0", "1"})
                self.assertLessEqual(int(job["first"]), int(job["first_visible"]))
                self.assertLessEqual(int(job["accepted"]), int(job["final_visible"]))
                if job["edited"] == "0":
                    self.assertEqual(job["first"], job["accepted"])
                    self.assertEqual(job["first_visible"], job["final_visible"])
                if not int(job["review"]):
                    self.assertEqual(job["edited"], "0")
            if index < 60:
                self.assertNotIn(case, original)
                original[case] = (a["group"], a["arm"])
            else:
                self.assertEqual(original[case], (a["group"], b["arm"]))
        self.assertEqual(len(original), 30)
        for family in FAMILIES:
            for arm in ["direct", "selected"]:
                self.assertEqual(list(original.values()).count((family, arm)), 3)
        self.assertEqual({j["group"] for j in self.jobs[:10]}, FAMILIES)
        self.assertEqual({j["group"] for j in self.jobs[60:]}, FAMILIES)

    def test_raw_usage_and_prices(self):
        rates = {SOL: [50, 2.5, 250], LUNA: [2.5, 0.25, 12.5]}
        self.assertEqual(self.panel["rate_date"], "2026-12-17")
        self.assertEqual(self.panel["rates_per_million_input_cached_output"], rates)
        self.assertEqual(self.panel["stages"], 138)
        self.assertEqual(len(self.stages), 138)
        self.assertEqual(sum(int(s["requests"]) for s in self.stages), self.panel["requests"])
        for job in self.jobs:
            stages = [s for s in self.stages if s["workflow"] == job["workflow"]]
            roles = ["owner", "review"] if int(job["review"]) else ["owner"]
            self.assertEqual([s["role"] for s in stages], roles)
            for stage in stages:
                model = job["model"] if stage["role"] == "owner" else SOL
                self.assertEqual(stage["model"], model)
                self.assertEqual(stage["effort"], "low" if model == LUNA else "high")
                i, c, o, r = (D(stage[k]) for k in ("input", "cached", "output", "reasoning"))
                self.assertTrue(0 <= c <= i and 0 <= r <= o)
                self.assertGreater(int(stage["requests"]), 0)
                self.assertGreater(D(stage["seconds"]), 0)
                a, b, t = map(D, rates[model])
                self.assertEqual(D(stage["credits"]) * 10**6, (i - c)*a + c*b + o*t)
                self.assertEqual(D(stage["cold"]) * 10**6, i*a + o*t)
            for key in ("credits", "cold"):
                self.assertEqual(D(job[key]), sum(D(s[key]) for s in stages))
            self.assertLessEqual(sum(D(s["seconds"]) for s in stages), D(job["wall"]))
            self.assertEqual(int(job["tokens"]), sum(int(s["input"]) + int(s["output"]) for s in stages))
        tokens = sum(int(j["tokens"]) for j in self.jobs)
        self.assertEqual(self.panel["tokens"], tokens)
        parts = self.data["retained_tokens"]["components"]
        self.assertEqual(parts["expanded_workloads"], tokens)
        self.assertEqual(parts["installed_check"], 11026)

    def test_matched_results_by_workload(self):
        for phase in ("primary", "repeat"):
            for group in FAMILIES | {"all", "switched"}:
                result = self.panel[phase][group]
                subset = [j for j in self.jobs if j["phase"] == phase and (
                    group in ("all", j["group"]) or (group == "switched" and j["group"] != "control"))]
                by_arm = {}
                for arm in ("direct", "selected"):
                    jobs = [j for j in subset if j["arm"] == arm]
                    by_arm[arm] = {j["case"]: j for j in jobs}
                    total = result[arm]
                    self.assertEqual(len(jobs), total["n"])
                    for key in ("credits", "cold", "wall", "first", "accepted", "tokens", "edited"):
                        self.assertEqual(sum(D(j[key]) for j in jobs), D(str(total[key])))
                    times = [float(j["wall"]) for j in jobs]
                    self.assertAlmostEqual(statistics.median(times), total["median"], places=5)
                    self.assertEqual(max(times), total["slowest"])
                    self.assertEqual(sum(j["first"] < j["accepted"] for j in jobs), total["rescued"])
                    self.assertEqual(sum(j["first"] > j["accepted"] for j in jobs), total["regressed"])
                direct, selected = by_arm["direct"], by_arm["selected"]
                for side, other, key in ((direct, selected, "direct_only"), (selected, direct, "selected_only")):
                    self.assertEqual([k for k in side if side[k]["accepted"] > other[k]["accepted"]], result[key])
                for key in ("credits", "cold", "wall"):
                    a, b = result["direct"][key], result["selected"][key]
                    stats = result[key + "_change"]
                    self.assertAlmostEqual(b/a, stats["ratio"])
                    pairs = [(float(direct[k][key]), float(selected[k][key])) for k in direct]
                    self.assertEqual(stats["lower"], sum(y < x for x, y in pairs))
                    if len(pairs) > 1:
                        omit = [(b - y)/(a - x) for x, y in pairs]
                        self.assertEqual(len(stats["omit_range"]), 2)
                        self.assertAlmostEqual(min(omit), stats["omit_range"][0])
                        self.assertAlmostEqual(max(omit), stats["omit_range"][1])

    def test_recovered_files_do_not_replace_failed_submissions(self):
        recovered = self.panel["diagnostic_replay"]["rows"]
        self.assertEqual(len({item["workflow"] for item in recovered}), 7)
        for item in recovered:
            job = self.jobs[item["workflow"] - 1]
            self.assertEqual((job["case"], job["phase"]), (item["case"], item["phase"]))
            self.assertEqual((job["first"], job["edited"], job["accepted"]), ("0", "1", "1"))
        primary = [item for item in recovered if item["phase"] == "primary"]
        self.assertEqual(len(primary), 6)
        self.assertEqual(sum(item["visible"] and item["withheld"] for item in primary), 5)

    def test_headlines_use_the_correct_sample(self):
        readme = (ROOT / "README.md").read_text()
        report = (DOCS / "expanded.md").read_text()
        for field in ("credits", "wall"):
            primary = self.panel["primary"]
            delta = primary["all"][field + "_change"]["ratio"] - 1
            self.assertIn(f"{abs(delta)*100:.1f}%", readme)
            self.assertIn(f"{abs(delta)*100:.1f}%", report)
            self.assertIn(f'{100*(1-primary["diagnosis"][field + "_change"]["ratio"]):.1f}%', report)
            launch = self.data["launch_builds"]["primary"]["sensitivity"][field]
            self.assertIn(f'{100*(1-launch["ratio"]):.1f}%', readme)
        related = (DOCS / "launch.md").read_text()
        for sample in ("reviewed_builds", "mixed"):
            panel = self.data["selector_checks"][sample]
            for field in ("wall", "credits", "cold"):
                change = panel["selected"][field] / panel["direct"][field] - 1
                self.assertIn(f"{abs(change)*100:.1f}%", related)

        mixed = self.data["selector_checks"]["mixed"]
        for arm in mixed.values():
            self.assertAlmostEqual(arm["build_seconds"] + arm["repair_seconds"], arm["wall"])
            self.assertIn(f'{arm["build_seconds"]:.2f}', related)

    def test_public_scope(self):
        report = (DOCS / "expanded.md").read_text()
        for case in {j["case"] for j in self.jobs}:
            self.assertIn(f"| {case} |", report)
        for file in ("README.md", "docs/testing.md", "references/research.md"):
            self.assertIn("expanded.md", (ROOT / file).read_text())
