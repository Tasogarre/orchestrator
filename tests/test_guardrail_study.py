"""Check paired assignments, accounting and timing against the published stage data."""

from collections import Counter, defaultdict
import csv
import json
import subprocess
import sys
from decimal import Decimal
from pathlib import Path
import unittest


DOCS = Path(__file__).resolve().parents[1] / "docs"


def records(name):
    with (DOCS / name).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


class GuardrailStudyTests(unittest.TestCase):
    def test_public_scope_is_fixed_to_held_out_pairs(self):
        study = json.loads((DOCS / "results.json").read_text())["guardrail_study"]
        self.assertEqual(set(study), {"date", "rates_reference", "reference_date", "scope", "held_out"})
        self.assertEqual(set(study["held_out"]), {
            "forecast", "frozen", "blind_grades", "selector", "skill", "delegated",
            "delegated_delay_misses", "same_owner_delay_misses", "delegated_savings_misses", "D", "H"
        })
        jobs = records("guardrail-workflows.csv")
        stages = records("guardrail-stages.csv")
        self.assertEqual((len(jobs), len(stages)), (18, 36))
        self.assertNotIn("loop", jobs[0])
        self.assertNotIn("loop", stages[0])
        self.assertCountEqual([(r["case"], r["arm"]) for r in jobs],
                              [(k + str(i), a) for i in range(4, 7) for k in "BCR" for a in "DH"])

    def test_reconcile_independent_pairs(self):
        data = json.loads((DOCS / "results.json").read_text())
        rates = data["owner_study"]["rates_per_million_input_cached_output"]
        panel = data["guardrail_study"]["held_out"]
        rows = records("guardrail-workflows.csv")
        stages = defaultdict(list)
        for s in records("guardrail-stages.csv"):
            stages[s["workflow"]].append(s)
        self.assertCountEqual(stages.keys(), [j["order"] for j in rows])
        sums = {"D": Counter(), "H": Counter()}
        costs = {}
        for j in rows:
            for field in ("luna", "first", "accepted", "edited", "format_owner", "format_finish"):
                self.assertIn(j[field], ("0", "1"))
            totals = sums[j["arm"]]
            totals.update(n=1, first=int(j["first"]), accepted=int(j["accepted"]), wall=float(j["wall"]))
            pair = stages[j["order"]]
            self.assertCountEqual([s["role"] for s in pair], ["owner", "finish"])
            self.assertEqual(j["format_finish"], "1")
            if int(j["luna"]):
                self.assertEqual((j["arm"], j["case"][0]), ("H", "B"))
            cost_before = totals["credits"]
            for s in pair:
                luna = int(j["luna"]) and s["role"] == "owner"
                self.assertEqual((s["model"], s["effort"]),
                                 ("gpt-6-luna", "max") if luna else ("gpt-6.2-sol", "high"))
                price, hit, output = (Decimal(str(n)) for n in rates[s["model"]])
                i, c, o = (int(s[key]) for key in ("input", "cached", "output"))
                self.assertTrue(0 <= c <= i and 0 <= int(s["reasoning"]) <= o)
                totals.update(stages=1, tokens=i + o, requests=int(s["requests"]),
                              credits=((i - c) * price + c * hit + o * output) / 1_000_000,
                              cold=(i * price + o * output) / 1_000_000)
            costs[j["case"], j["arm"]] = totals["credits"] - cost_before
        self.check_limits(panel, rows, costs)
        for arm, counts in sums.items():
            self.assertEqual(set(panel[arm]), set(counts))
            for key, value in counts.items():
                self.assertAlmostEqual(panel[arm][key], float(value))

    def check_limits(self, panel, rows, costs):
        direct = {r["case"]: r for r in rows if r["arm"] == "D"}
        outcomes = Counter()
        for r in rows:
            if r["arm"] != "H":
                continue
            case = r["case"]
            baseline = Decimal(direct[case]["wall"])
            missed = Decimal(r["wall"]) - baseline > max(15, baseline / 2)
            if int(r["luna"]):
                outcomes["delegated"] += 1
                outcomes["delegated_delay_misses"] += missed
                outcomes["delegated_savings_misses"] += 5 * costs[case, "H"] > 4 * costs[case, "D"]
            else:
                outcomes["same_owner_delay_misses"] += missed
        for key in ("delegated", "delegated_delay_misses", "delegated_savings_misses", "same_owner_delay_misses"):
            self.assertEqual(outcomes[key], panel[key])

    def test_replay_frozen_build_forecasts(self):
        data = json.loads((DOCS / "results.json").read_text())
        panel = data["guardrail_study"]["held_out"]
        forecasts = panel["forecast"]
        count = panel["D"]["n"] // 3
        budget = sum(Decimal(str(forecasts[k][1])) for k in ("BD", "CD", "RD")) * count
        args = [str(forecasts[k][i]) for i in (0, 1) for k in ("BD", "BH")]
        reserved, delegated = "0", 0
        for _ in range(count):
            output = subprocess.check_output([
                sys.executable, str(DOCS.parent / "scripts/first_owner.py"),
                "--work", "independent-build", "--checks", "--settled", "--luna-ready",
                "--sol-finish-booked", "--forecast", *args, "--batch-seconds", str(budget), reserved
            ])
            plan = json.loads(output)
            reserved = plan["next_reserved_seconds"]
            delegated += plan["model"] == "gpt-6-luna"
        self.assertEqual(delegated, panel["delegated"])
        self.assertLessEqual(4 * Decimal(reserved), budget)
