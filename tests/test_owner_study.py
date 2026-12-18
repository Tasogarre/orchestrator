"""Reconstruct both studies from the public, anonymised measurements."""

from collections import Counter, defaultdict
import csv
import itertools
import json
from pathlib import Path
import subprocess
import sys
import unittest


DOCS = Path(__file__).resolve().parents[1] / "docs"


def read_csv(name):
    with (DOCS / name).open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source))


def study(row):
    return "retest" if row["cohort"] == "retest" else "pilot"


class OwnerStudyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((DOCS / "results.json").read_text())["owner_study"]
        cls.jobs = read_csv("owner-workflows.csv")
        cls.stages = defaultdict(list)
        for row in read_csv("owner-stages.csv"):
            cls.stages[row["study"], row["workflow"]].append(row)

    def test_historical_mix_with_class_means_replays_host_assignments(self):
        selector = DOCS.parent / "scripts/first_owner.py"
        work = {"B": "independent-build", "C": "coupled", "R": "review"}
        hosts = [j for j in self.jobs if j["cohort"] == "retest" and j["arm"] == "H"]
        self.assertEqual(len(hosts), 18)
        # Retrospective sensitivity only. These estimates use outcomes from this same panel.
        builds = [self.totals(j for j in self.jobs if j["cohort"] == "retest"
                              and j["case"].startswith("B") and j["arm"] == arm)
                  for arm in "DH"]
        forecast = [f"{b[key] / b['n']:.6f}" for key in ("credits", "wall") for b in builds]
        batch = self.data["studies"]["retest"]["D"]["wall"]
        reserved = "0"
        for job in hosts:
            with self.subTest(case=job["case"]):
                output = subprocess.check_output([
                    sys.executable, str(selector), "--work", work[job["case"][0]],
                    "--settled", "--checks", "--luna-ready", "--sol-finish-booked",
                    "--forecast", *forecast, "--batch-seconds", f"{batch:.6f}", reserved
                ])
                route = json.loads(output)
                reserved = route["next_reserved_seconds"]
                stages = self.stages["retest", job["order"]]
                owner, = [s for s in stages if s["role"] == "owner"]
                self.assertEqual((route["model"], route["effort"], route["review_owner"]),
                                 (owner["model"], owner["effort"], "harness"))

    def test_allocation_and_review_parity(self):
        self.assertEqual(Counter(j["cohort"] for j in self.jobs),
                         {"pilot": 48, "validation": 16, "retest": 54})
        self.assertEqual(len(self.stages), len(self.jobs))
        self.assertEqual(set(self.stages), {(study(j), j["order"]) for j in self.jobs})
        cases = defaultdict(list)
        for j in self.jobs:
            cases[study(j), j["case"]].append(j["arm"])
            stages = self.stages[study(j), j["order"]]
            roles = Counter(s["role"] for s in stages)
            self.assertEqual(roles, +Counter(owner=1, finish=1, child=int(j["children"])))
            for stage in stages:
                if stage["role"] == "child":
                    self.assertEqual((stage["model"], stage["effort"]), ("gpt-6-luna", "max"))
                if stage["role"] == "finish":
                    self.assertEqual((stage["model"], stage["effort"]), ("gpt-6.2-sol", "high"))
                if stage["role"] == "owner":
                    luna = j["arm"] == "L" or (j["arm"] == "H" and j["case"].startswith("B"))
                    self.assertEqual((stage["model"], stage["effort"]),
                                     ("gpt-6-luna", "max") if luna else ("gpt-6.2-sol", "high"))
            if j["arm"] == "F":
                self.assertEqual(roles["child"], 4)
                self.assertGreater(float(j["overlap_seconds"]), 0)
        for (panel, case), arms in cases.items():
            if panel == "pilot":
                self.assertCountEqual(arms, "DPLF" if case.startswith("P") else "DP")
        for group in "CBR":
            self.assertCountEqual([tuple(cases["retest", f"{group}{n}"]) for n in range(1, 7)],
                                  itertools.permutations("DHP"))

    def totals(self, jobs):
        sums = Counter()
        for j in jobs:
            sums.update(n=1, wall=float(j["wall_seconds"]))
            for key in ("first", "accepted", "children", "edited"):
                sums[key] += int(j[key])
            for s in self.stages[study(j), j["order"]]:
                base, read, out = self.data["rates_per_million_input_cached_output"][s["model"]]
                i, c, o = (int(s[k]) for k in ("input", "cached", "output"))
                self.assertTrue(0 <= c <= i and 0 <= int(s["reasoning"]) <= o)
                sums.update(tokens=i + o, stages=1, requests=int(s["requests"]),
                            credits=((i - c) * base + c * read + o * out) / 1e6,
                            cold=(i * base + o * out) / 1e6)
        return sums

    def check_totals(self, actual, expected):
        self.assertEqual(set(actual), set(expected))
        for field, value in expected.items():
            self.assertAlmostEqual(actual[field], value, delta=0.00002 if field == "wall" else 1e-7)

    def test_reprice_every_workflow_and_reconstruct_forecast(self):
        self.assertEqual(set(self.data["studies"]), {"pilot", "validation", "retest"})
        for cohort, arms in self.data["studies"].items():
            self.assertCountEqual(arms, "DHP" if cohort == "retest" else "DFLP")
            for arm, published in arms.items():
                actual = self.totals(j for j in self.jobs if j["cohort"] == cohort and j["arm"] == arm)
                self.check_totals(actual, published)
        old = [j for j in self.jobs if study(j) == "pilot"]
        for name, build in (("direct", "D"), ("mixed", "L")):
            selected = [j for j in old if j["arm"] == (build if j["case"].startswith("P") else "D")]
            self.check_totals(self.totals(selected), self.data["replay_only"][name])

    def test_comparisons_include_the_same_cases(self):
        self.assertCountEqual(self.data["retest_comparisons"], "HP")
        for arm, groups in self.data["retest_comparisons"].items():
            self.assertEqual(set(groups), {"all", "C", "B", "R"})
            for group, stats in groups.items():
                jobs = [j for j in self.jobs if study(j) == "retest"
                        and (group == "all" or j["case"].startswith(group))]
                direct = self.totals(j for j in jobs if j["arm"] == "D")
                route = self.totals(j for j in jobs if j["arm"] == arm)
                self.assertEqual(direct["n"], route["n"])
                self.assertEqual(set(stats["ratios"]), {"credits", "cold", "wall", "tokens"})
                for k, ratio in stats["ratios"].items():
                    self.assertAlmostEqual(route[k] / direct[k], ratio, delta=1e-6)
