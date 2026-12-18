"""Reconcile measured launch results without model calls or private sessions."""
import csv
from decimal import Decimal as D
import json
from pathlib import Path
import unittest

DOCS = Path(__file__).resolve().parents[1] / "docs"


def rows(filename):
    with (DOCS / filename).open(newline="") as stream:
        return list(csv.DictReader(stream))


class LaunchEvidence(unittest.TestCase):
    def test_reprice_and_reconstruct_matched_deliveries(self):
        data = json.loads((DOCS / "results.json").read_text())
        panel = data["launch_builds"]
        jobs = rows("launch-workflows.csv")
        stages = rows("launch-stages.csv")
        self.assertEqual(panel["rate_date"], "2026-12-17")
        self.assertEqual(len(jobs), 18)
        self.assertEqual(len(stages), 36)
        self.assertEqual(panel["requests"], sum(int(row["requests"]) for row in stages))
        self.assertEqual([int(j["workflow"]) for j in jobs], list(range(1, 19)))
        for j in jobs:
            pair = [s for s in stages if s["workflow"] == j["workflow"]]
            self.assertEqual([s["role"] for s in pair], ["owner", "review"])
            self.assertGreaterEqual(D(j["wall"]), sum(D(s["seconds"]) for s in pair))
            self.assertEqual(int(j["tokens"]), sum(int(s["input"]) + int(s["output"]) for s in pair))
            for s in pair:
                luna = s["role"] == "owner" and j["owner"] == "Luna"
                route = ("gpt-6-luna", "low") if luna else ("gpt-6.2-sol", "high")
                self.assertEqual((s["model"], s["effort"]), route)
                p, q, r = map(lambda v: D(str(v)), panel["rates_per_million_input_cached_output"][s["model"]])
                i, c, o = (D(s[k]) for k in ("input", "cached", "output"))
                self.assertTrue(0 <= c <= i and 0 <= D(s["reasoning"]) <= o)
                self.assertEqual(D(s["credits"]) * 1_000_000, (i-c)*p + c*q + o*r)
                self.assertEqual(D(s["cold"]) * 1_000_000, i*p + o*r)
            for field in ("credits", "cold"):
                self.assertEqual(D(j[field]), sum(D(s[field]) for s in pair))

        first = {}
        for phase, count in (("primary", 6), ("repeat", 3)):
            group = panel[phase]
            subset = [j for j in jobs if j["phase"] == phase]
            self.assertEqual(len({j["case"] for j in subset}), count)
            for a, b in zip(subset[::2], subset[1::2]):
                self.assertEqual(a["case"], b["case"])
                self.assertEqual({a["owner"], b["owner"]}, {"Sol", "Luna"})
                if phase == "primary":
                    first[a["case"]] = a["owner"]
                else:
                    self.assertNotEqual(first[a["case"]], a["owner"])
            for owner in ("Sol", "Luna"):
                part = [j for j in subset if j["owner"] == owner]
                self.assertEqual(len(part), count)
                for field in ("credits", "cold", "wall", "tokens", "accepted", "first", "edited"):
                    self.assertEqual(sum(D(j[field]) for j in part), D(str(group[owner][field])))
            for field in ("credits", "cold", "wall"):
                sol, luna = (group[owner][field] for owner in ("Sol", "Luna"))
                stats = group["sensitivity"][field]
                self.assertAlmostEqual(stats["ratio"], luna/sol)
                lookup = {(r["case"], r["owner"]): float(r[field]) for r in subset}
                pairs = [(x, lookup[k, "Luna"]) for (k, owner), x in lookup.items() if owner == "Sol"]
                self.assertEqual(stats["lower_pairs"], sum(y < x for x, y in pairs))
                omitted = [(luna-y)/(sol-x) for x, y in pairs]
                for actual, expected in zip(stats["omit_one_range"], (min(omitted), max(omitted))):
                    self.assertAlmostEqual(actual, expected)
        self.assertEqual(sum(int(j["tokens"]) for j in jobs), panel["tokens"])
        self.assertEqual(data["retained_tokens"]["components"]["launch_evaluation"],
                         panel["tokens"] + panel["other_retained_tokens"])
