"""Reconstruct the two final comparisons without making any model calls."""

from collections import Counter, defaultdict
import csv
from decimal import Decimal as D
import json
from pathlib import Path
import random
import statistics
import unittest


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
SOL, LUNA = "gpt-6.2-sol", "gpt-6-luna"
MODELS = {"direct": SOL, "selected": LUNA}
FORMATS = ("plain", "enforced")
RATES = {SOL: [50, 2.5, 250], LUNA: [2.5, 0.25, 12.5]}


def rows(name):
    with (DOCS / f"final-{name}.csv").open(newline="") as stream:
        return list(csv.DictReader(stream))


def total(records, key):
    return sum(D(r[key]) for r in records)


class FinalEvidence(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.jobs = rows("workflows")
        cls.stages = rows("stages")
        cls.data = json.loads((DOCS / "results.json").read_text(), parse_float=D)
        cls.panel = cls.data["final_confirmation"]
        cls.diagnoses = [j for j in cls.jobs if j["panel"] == "diagnosis"]
        cls.formats = [j for j in cls.jobs if j["panel"] != "diagnosis"]

    def test_fixed_schedule(self):
        self.assertEqual(self.panel["workflows"], 168)
        self.assertEqual([int(j["workflow"]) for j in self.jobs], list(range(1, 169)))
        self.assertEqual(Counter(j["panel"] for j in self.jobs),
                         {"diagnosis": 120, "prior": 24, "fresh": 24})
        self.assertEqual(Counter(j["round"] for j in self.diagnoses),
                         {str(i): 12 for i in range(1, 11)})
        cases = defaultdict(list)
        for j in self.jobs:
            cases[j["case"]].append(j)
        self.assertEqual(len(cases), 72)
        order = Counter()
        first = Counter()
        for case, records in cases.items():
            self.assertEqual(len({(j["round"], j["panel"], j["project"]) for j in records}), 1)
            initial = records[0]
            diagnosis = initial["panel"] == "diagnosis"
            formats = ["plain"] if diagnosis else FORMATS
            conditions = [(j["arm"], j["format"]) for j in records]
            self.assertCountEqual(conditions, [(a, f) for a in MODELS for f in formats])
            if diagnosis:
                project = initial["project"]
                group = 1 if project in ("more-itertools", "Click") else 2
                if project == "Original services":
                    group = 3
                first[initial["round"], group, initial["arm"]] += 1
            else:
                order.update(enumerate(conditions))
        self.assertEqual(first, {(str(i), group, arm): 1 for i in range(1, 11)
                                 for group in (1, 2, 3) for arm in MODELS})
        self.assertEqual(order, {(i, (arm, fmt)): 3 for i in range(4)
                                 for arm in MODELS for fmt in FORMATS})

    def test_owner_schema_and_reviewer(self):
        self.assertEqual(len(self.stages), 336)
        self.assertEqual(self.panel["stages"], 336)
        self.assertEqual(total(self.stages, "schema"), 24)
        for j in self.jobs:
            stages = [s for s in self.stages if s["workflow"] == j["workflow"]]
            self.assertEqual([s["role"] for s in stages], ["owner", "review"])
            self.assertEqual(j["model"], MODELS[j["arm"]])
            self.assertEqual([s["model"] for s in stages], [j["model"], SOL])
            self.assertEqual([int(s["schema"]) for s in stages], [int(j["format"] == "enforced"), 0])
            for s in stages:
                self.assertEqual(s["effort"], "low" if s["model"] == LUNA else "high")
                self.assertGreater(int(s["requests"]), 0)
                self.assertGreater(D(s["seconds"]), 0)
            self.assertLessEqual(total(stages, "seconds"), D(j["wall"]))

    def test_prices_and_usage(self):
        self.assertEqual(self.panel["rate_date"], "2026-12-17")
        self.assertEqual(self.panel["rates_per_million_input_cached_output"], RATES)
        self.assertEqual(self.panel["requests"], total(self.stages, "requests"))
        for s in self.stages:
            i, c, o, r = (D(s[k]) for k in ("input", "cached", "output", "reasoning"))
            self.assertTrue(0 <= c <= i and 0 <= r <= o)
            a, b, t = map(D, RATES[s["model"]])
            self.assertEqual(D(s["credits"]) * 10**6, (i - c)*a + c*b + o*t)
            self.assertEqual(D(s["cold"]) * 10**6, i*a + o*t)
        for j in self.jobs:
            stages = [s for s in self.stages if s["workflow"] == j["workflow"]]
            self.assertEqual(D(j["tokens"]), total(stages, "input") + total(stages, "output"))
            for k in ("credits", "cold"):
                self.assertEqual(D(j[k]), total(stages, k))
        self.assertEqual(self.panel["tokens"], total(self.jobs, "tokens"))
        self.assertEqual(self.data["retained_tokens"]["components"]["final_confirmation"],
                         self.panel["tokens"])

    def test_scoring_boundaries(self):
        self.assertEqual(self.panel["rejected_controls"], 150)
        for j in self.jobs:
            for when, k in (("first", "first"), ("final", "accepted")):
                a, v, p = (int(j[x]) for x in (when + "_valid", when + "_visible", k))
                self.assertTrue(0 <= p <= v <= a <= 1)
                cause = j[when + "_cause"]
                if j["panel"] == "diagnosis":
                    self.assertIn(cause, ("correct", "incorrect", "unclear", "missing"))
                else:
                    self.assertEqual(cause, "")
            if j["edited"] == "0":
                for suffix in ("valid", "visible", "cause"):
                    self.assertEqual(j["first_" + suffix], j["final_" + suffix])
                self.assertEqual(j["first"], j["accepted"])

    def check_pair(self, jobs, panel, axis="arm"):
        names = list(MODELS) if axis == "arm" else FORMATS
        pairs = []
        for name in names:
            group = [j for j in jobs if j[axis] == name]
            pairs.append({j["case"]: j for j in group})
            summary = panel[name]
            self.assertEqual(summary["n"], len(group))
            for k in ("first", "accepted", "edited", "wall", "tokens", "credits", "cold"):
                self.assertEqual(summary[k], total(group, k))
            for when, k in (("first", "first"), ("final", "accepted")):
                valid = total(group, when + "_valid")
                self.assertEqual(summary[when + "_invalid"], len(group) - valid)
                self.assertEqual(summary[when + "_incorrect"], valid - total(group, k))
                if group[0]["panel"] == "diagnosis":
                    causes = [j[when + "_cause"] for j in group]
                    self.assertEqual(summary[when + "_causes"], Counter(causes))
                    self.assertEqual(summary[when + "_and_cause"],
                                     sum(j[k] == "1" and j[when + "_cause"] == "correct" for j in group))
            ids = {j["workflow"] for j in group}
            reviews = [s for s in self.stages if s["role"] == "review" and s["workflow"] in ids]
            for k in ("seconds", "credits"):
                self.assertEqual(summary["review_" + k], total(reviews, k))
            self.assertEqual(summary["rescued"], sum(j["first"] < j["accepted"] for j in group))
            self.assertEqual(summary["regressed"], sum(j["first"] > j["accepted"] for j in group))
            times = [D(j["wall"]) for j in group]
            self.assertEqual(summary["slowest"], max(times))
            self.assertEqual(summary["median"], statistics.median(times))
        a, b = pairs
        self.assertEqual(a.keys(), b.keys())
        for k in ("first_valid", "first", "accepted"):
            for name, x, y in zip(names, (a, b), (b, a)):
                self.assertEqual(panel[k + "_only"][name], sorted(c for c in x if x[c][k] > y[c][k]))
        for k in ("credits", "cold", "wall"):
            stat = panel[k + "_change"]
            diff = [D(b[c][k]) - D(a[c][k]) for c in a]
            self.assertEqual(stat["lower"], sum(x < 0 for x in diff))
            self.assertEqual(stat["higher"], sum(x > 0 for x in diff))
            self.assertEqual(stat["ratio"], round(panel[names[1]][k] / panel[names[0]][k], 8))
        self.assertEqual(panel["max_delay"], max([D(b[c]["wall"]) - D(a[c]["wall"]), c] for c in a))
        ok = not panel["accepted_only"][names[0]] and all(
            panel[names[1]][k] < panel[names[0]][k] for k in ("credits", "cold"))
        ok = ok and panel[names[1]]["wall"] <= panel[names[0]]["wall"]
        if jobs[0]["panel"] == "diagnosis":
            ok = ok and all(j["accepted"] == "0" or j["final_cause"] == "correct" for j in b.values())
        self.assertEqual(panel["meets_observed_rule"], ok)

    def test_diagnosis_pairs(self):
        self.check_pair(self.diagnoses, self.panel["diagnosis"])
        adapted = [j for j in self.diagnoses if j["project"] != "Original services"]
        self.assertEqual(len(adapted), 80)
        self.check_pair(adapted, self.panel["adapted"])

    def test_format_pairs(self):
        for key in ("prior", "fresh", "all"):
            cases = [j for j in self.formats if key == "all" or j["panel"] == key]
            panel = self.panel["submission"][key]
            for arm in MODELS:
                self.check_pair([j for j in cases if j["arm"] == arm], panel[arm], "format")
            enforced = [j for j in cases if j["format"] == "enforced"]
            self.check_pair(enforced, panel["enforced_comparison"])

    def test_public_report(self):
        report = (DOCS / "final.md").read_text()
        for case in {j["case"] for j in self.jobs}:
            self.assertIn(f"| {case} |", report)
        for path in ("README.md", "docs/testing.md", "references/research.md"):
            self.assertIn("final.md", (ROOT / path).read_text())
        for file in ("final-stages.csv", "final-workflows.csv", "results.json"):
            self.assertIn(file, report)

        for k in ("credits", "wall"):
            saving = 100 * (1 - self.panel["diagnosis"][k + "_change"]["ratio"])
            for path in ("README.md", "docs/testing.md", "docs/final.md"):
                self.assertIn(f"{saving:.1f}%", (ROOT / path).read_text())
            format_delta = self.panel["submission"]["all"]["selected"][k + "_change"]["ratio"] - 1
            self.assertIn(f"{abs(format_delta)*100:.1f}%", (ROOT / "README.md").read_text())

    def test_paired_intervals(self):
        # Draw a whole matched pair, preserving the original 20/20/20 allocation.
        spec = self.panel["bootstrap"]
        self.assertEqual((spec["seed"], spec["draws"]), (20261218, 20000))
        rng = random.Random(spec["seed"])
        groups = [defaultdict(dict) for _ in range(3)]
        for j in self.diagnoses:
            project = j["project"]
            group = 0 if project in ("more-itertools", "Click") else 1
            if project == "Original services":
                group = 2
            groups[group][j["case"]][j["arm"]] = j
        fields = ("credits", "cold", "wall", "first", "accepted")
        strata = []
        for cases in groups:
            self.assertEqual(len(cases), 20)
            strata.append([[float(cases[c][a][k]) for k in fields for a in MODELS]
                           for c in sorted(cases)])
        draws = defaultdict(list)
        for _ in range(spec["draws"]):
            sample = [row for group in strata for row in rng.choices(group, k=20)]
            sums = list(map(sum, zip(*sample)))
            for k, direct, selected in zip(fields, sums[::2], sums[1::2]):
                if k in ("first", "accepted"):
                    draws[k + "_difference"].append((selected - direct) / 60)
                else:
                    draws[k + "_ratio"].append(selected / direct)
        for k, values in draws.items():
            values.sort()
            for i, actual in zip((499, 19499), spec["intervals"][k]):
                self.assertAlmostEqual(values[i], float(actual), places=7)

    def test_project_and_order_sensitivity(self):
        def check(records, result):
            a, b = [[j for j in records if j["arm"] == arm] for arm in MODELS]
            self.assertEqual(result["n"], len(a))
            self.assertEqual(len(a), len(b))
            for k in ("first", "accepted"):
                self.assertEqual(result[k], [total(g, k) for g in (a, b)])
            for k in ("credits", "cold", "wall"):
                self.assertEqual(result["ratios"][k], round(total(b, k) / total(a, k), 8))

        sensitivity = self.panel["sensitivity"]
        for field in ("round", "project"):
            values = {j[field] for j in self.diagnoses}
            self.assertEqual(set(sensitivity[field]), values)
            for name in values:
                check([j for j in self.diagnoses if j[field] != name], sensitivity[field][name])
                if field == "project":
                    check([j for j in self.diagnoses if j[field] == name], self.panel["by_project"][name])
        first = {}
        for j in self.diagnoses:
            first.setdefault(j["case"], j["arm"])
        for arm in MODELS:
            check([j for j in self.diagnoses if first[j["case"]] == arm], sensitivity["first"][arm])
