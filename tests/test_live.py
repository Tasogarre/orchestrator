"""Reconstruct the public release measurements from anonymised receipts."""
import csv
from collections import Counter, defaultdict
import json
from pathlib import Path
import random
import unittest


DOCS = Path(__file__).resolve().parents[1] / "docs"
SOL = "gpt-6.2-sol"
LUNA = "gpt-6-luna"


def load(name):
    with (DOCS / name).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


class LiveStudy(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.jobs = load("live-workflows.csv")
        cls.stages = load("live-stages.csv")
        cls.data = json.loads((DOCS / "results.json").read_text())
        cls.study = cls.data["installed_routes"]
        cls.panels = cls.study["panels"]

    def test_adjacent_pairs_and_balanced_order(self):
        self.assertEqual(self.study["workflows"], 120)
        self.assertEqual([int(r["workflow"]) for r in self.jobs], list(range(1, 121)))
        grouped = defaultdict(list)
        for row in self.jobs:
            grouped[row["case"]].append(row)
        self.assertEqual(len(grouped), 60)
        order = Counter()
        for a, b in grouped.values():
            self.assertEqual(int(a["workflow"]) + 1, int(b["workflow"]))
            self.assertEqual([a["position"], b["position"]], ["1", "2"])
            self.assertEqual({a["arm"], b["arm"]}, {"direct", "routed"})
            for key in ["block", "stratum", "project", "kind"]:
                self.assertEqual(a[key], b[key])
            order[a["block"], a["stratum"], a["arm"]] += 1
        self.assertEqual(order, {(str(i), group, arm): 1 for i in range(1, 7)
                                 for group in ["library-a", "library-b", "fulfilment", "processing", "builds"]
                                 for arm in ["direct", "routed"]})

    def test_pricing_receipts_and_scope(self):
        prices = {SOL: [50, 2.5, 250], LUNA: [2.5, 0.25, 12.5]}
        self.assertEqual(self.study["rate_date"], "2026-12-17")
        self.assertEqual(self.study["rates_per_million_input_cached_output"], prices)
        self.assertEqual(len(self.stages), 239)
        self.assertEqual(sum(int(x["complete"]) for x in self.stages), 238)
        self.assertEqual(self.study["metered_stages"], 238)
        self.assertEqual(self.study["stages"], len(self.stages))
        for job in self.jobs:
            stages = [s for s in self.stages if s["workflow"] == job["workflow"]]
            metered = job["metered"] == "1"
            self.assertEqual(len(stages), 2 if metered else 1)
            for role, stage in zip(["owner", "review"], stages):
                self.assertEqual(stage["workflow"], job["workflow"])
                self.assertEqual(role, stage["role"])
                routed = role == "owner" and job["arm"] == "routed"
                self.assertEqual(stage["model"], LUNA if routed else SOL)
                self.assertEqual(stage["effort"], "low" if routed else "high")
                self.assertEqual(int(stage["schema"]), int(routed))
                if stage["complete"] == "0":
                    self.assertFalse(metered)
                    self.assertEqual(job["workflow"], "66")
                    self.assertEqual(job["accepted"], "0")
                    for field in ("tokens", "credits", "cold"):
                        self.assertEqual(stage[field], "")
                        self.assertEqual(job[field], "")
                    continue
                self.assertGreater(int(stage["requests"]), 0)
                a, b, c = prices[stage["model"]]
                x, h, y = (int(stage[k]) for k in ("input", "cached", "output"))
                self.assertTrue(0 <= h <= x and 0 <= int(stage["reasoning"]) <= y)
                self.assertEqual(x + y, int(stage["tokens"]))
                self.assertAlmostEqual(((x-h)*a + h*b + y*c)/1e6, float(stage["credits"]), 9)
                self.assertAlmostEqual((x*a + y*c)/1e6, float(stage["cold"]), 9)
            if not metered:
                continue
            for field in ["tokens", "credits", "cold"]:
                self.assertAlmostEqual(sum(float(s[field]) for s in stages), float(job[field]), 9)
            self.assertGreaterEqual(float(job["wall"]), float(job["runner"]))
            self.assertGreaterEqual(float(job["runner"]), sum(float(s["seconds"]) for s in stages) - 0.000002)
        for field in ["tokens", "requests"]:
            self.assertEqual(self.study[field], sum(int(s[field]) for s in self.stages if s["complete"] == "1"))
        self.assertEqual(self.data["retained_tokens"]["components"]["installed_routes"], self.study["tokens"])

    def test_acceptance_and_decision(self):
        for j in self.jobs:
            for stage, status in [("initial", "first"), ("final", "accepted")]:
                build = j["kind"] == "build"
                objective = j[stage + "_grade"] == ("heldout" if build else "exact")
                accepted = objective and (build or j[stage + "_cause"] == "correct")
                if objective:
                    self.assertEqual(j[stage + "_host"], "1")
                self.assertEqual(int(j[status]), int(accepted))
        for panel, n in [("combined", 60), ("diagnosis", 48), ("build", 12), ("adapted", 24), ("fresh", 24)]:
            group = self.panels[panel]
            self.assertEqual(n, group["attempts"]["direct"]["n"])
            rows = [r for r in self.jobs if panel in ["combined", r["kind"]]
                    or panel == "fresh" and r["stratum"] in ["fulfilment", "processing"]
                    or panel == "adapted" and r["stratum"].startswith("library")]
            incomplete = {r["case"] for r in rows if r["metered"] == "0"}
            self.assertEqual(len(incomplete), int(panel in ("combined", "fresh", "diagnosis")))
            for label in ["direct", "routed"]:
                jobs = [r for r in rows if r["arm"] == label]
                attempts = group["attempts"][label]
                self.assertEqual(attempts["n"], len(jobs))
                for key in ["first", "accepted", "metered", "wall"]:
                    self.assertAlmostEqual(attempts[key], sum(float(r[key]) for r in jobs))
            rows = [r for r in rows if r["case"] not in incomplete]
            n -= len(incomplete)
            self.assertEqual(group["n"], n)
            self.assertEqual(group["decision"], "incomplete" if incomplete else
                             "met" if group["observed_gate"] else "missed")
            arms = [[r for r in rows if r["arm"] == label] for label in ["direct", "routed"]]
            for label, arm in zip(["direct", "routed"], arms):
                self.assertEqual(len(arm), n)
                for field in ["first", "accepted", "credits", "cold", "wall", "tokens"]:
                    self.assertAlmostEqual(group[label][field], sum(float(r[field]) for r in arm))
                self.assertEqual(group[label]["rescued"], sum(r["first"] < r["accepted"] for r in arm))
            pairs = list(zip(*arms))
            losses = [a["case"] for a, b in pairs if a["accepted"] > b["accepted"]]
            self.assertEqual(losses, group["losses"])
            self.assertEqual(group["slower"], sum(float(a["wall"]) < float(b["wall"]) for a, b in pairs))
            a, b = group["direct"], group["routed"]
            for field, pct in group["savings_pct"].items():
                self.assertAlmostEqual(pct, round(100*(1-b[field]/a[field]), 4))
            self.assertEqual(group["observed_gate"], not losses and b["credits"] < a["credits"]
                             and b["cold"] < a["cold"] and b["wall"] <= a["wall"])

    def test_bootstrap_replays_whole_pairs(self):
        for panel in ("diagnosis", "build"):
            groups = defaultdict(list)
            fields = ("credits", "cold", "wall")
            for i in range(0, len(self.jobs), 2):
                pair = self.jobs[i:i+2]
                if pair[0]["kind"] != panel or any(j["metered"] == "0" for j in pair):
                    continue
                d, r = sorted(pair, key=lambda item: item["arm"])
                groups[d["stratum"]].append(tuple(float(row[k]) for k in fields for row in (d, r)))
            rng = random.Random(19122026)
            samples = defaultdict(list)
            for _ in range(20000):
                draw = [row for group in sorted(groups)
                        for row in rng.choices(groups[group], k=len(groups[group]))]
                totals = list(map(sum, zip(*draw)))
                for key, a, b in zip(fields, totals[::2], totals[1::2]):
                    samples[key].append(round(100*(1-b/a), 4))
            for key in fields:
                values = sorted(samples[key])
                self.assertEqual([values[499], values[19499]], self.panels[panel]["intervals"][key])

    def test_published_counts_include_failures_and_exclude_missing_costs(self):
        report = (DOCS / "live.md").read_text()
        readme = (DOCS.parent / "README.md").read_text()
        self.assertEqual(len({r["case"] for r in self.jobs}), 60)
        for case in {r["case"] for r in self.jobs}:
            self.assertEqual(report.count(f"| `{case}` |"), 1)
        for name in ("diagnosis", "build"):
            panel = self.panels[name]
            for key in ("credits", "wall"):
                self.assertIn(f"{panel['savings_pct'][key]:.1f}%", readme)
            for arm in ("direct", "routed"):
                counts = panel["attempts"][arm]
                for text in (readme, report):
                    self.assertIn(f"{counts['accepted']}/{counts['n']}", text)
        self.assertIn("47 pairs", readme)
        self.assertIn(f"{self.study['tokens']:,}", report)
        self.assertEqual(self.panels["diagnosis"]["attempts"]["losses"],
                         ["library-a-roster", "fulfilment-sleeves"])
