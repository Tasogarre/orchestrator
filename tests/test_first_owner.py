"""The preflight decision uses only caller declarations and starts no models."""
import json
from pathlib import Path
import subprocess
import sys
import unittest


SELECTOR = Path(__file__).resolve().parents[1] / "scripts/first_owner.py"
READY = ["--work", "independent-build",
            "--settled", "--checks", "--luna-ready", "--sol-finish-booked"]
FORECAST = ["--forecast", "10", "8", "60", "75"]
ELIGIBLE = READY + FORECAST


class FirstOwnerTests(unittest.TestCase):
    def invoke(self, *args):
        return subprocess.run([sys.executable, str(SELECTOR), *args],
                              capture_output=True, text=True)

    def choose(self, *args):
        result = self.invoke(*args)
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def test_one_owner_with_a_real_finish(self):
        plan = self.choose(*ELIGIBLE)
        self.assertEqual((plan["model"], plan["effort"]), ("gpt-6-luna", "max"))
        self.assertEqual(plan["review_owner"], "harness")
        self.assertEqual(plan, self.choose(*ELIGIBLE, "--priority", "cost"))

    def test_missing_evidence_never_earns_a_handoff(self):
        for missing in ["--work", *READY[2:]]:
            with self.subTest(missing=missing):
                args = ELIGIBLE[2:] if missing == "--work" else [a for a in ELIGIBLE if a != missing]
                plan = self.choose(*args)
                self.assertEqual((plan["model"], plan["effort"]), ("gpt-6.2-sol", "high"))
                self.assertEqual(plan["review_owner"], None if missing == "--sol-finish-booked" else "harness")

    def test_speed_or_shared_work_stays_direct(self):
        for work in ("coupled", "review"):
            self.assertEqual(self.choose("--work", work, *ELIGIBLE[2:])["model"], "gpt-6.2-sol")
        self.assertEqual(self.choose(*ELIGIBLE, "--priority", "speed")["model"], "gpt-6.2-sol")
        self.assertIsNone(self.choose()["review_owner"])

    def test_missing_forecast_stays_direct(self):
        self.assertEqual(self.choose(*READY)["model"], "gpt-6.2-sol")

    def test_exact_cost_and_time_boundaries(self):
        for cost, direct, routed, batch, reserved, eligible in [
            ("0.8", "20", "35", "60", "0", True),
            ("0.800001", "20", "35", "60", "0", False),
            ("0.7", "20", "35.01", "100", "0", False),
            ("0.7", "60", "90", "150", "7.5", True),
            ("0.7", "60", "90.01", "200", "0", False),
            ("0.7", "60", "90", "150", "7.51", False),
            ("0.7", "60", "70", "59", "0", False),
            ("0.7", "60", "50", "100", "26", False),
        ]:
            with self.subTest(cost=cost, direct=direct, routed=routed, batch=batch, reserved=reserved):
                plan = self.choose(*READY, "--forecast", "1", cost, direct, routed,
                                   "--batch-seconds", batch, reserved)
                self.assertEqual(plan["model"] == "gpt-6-luna", eligible)

    def test_batch_carries_reservations_forward_without_borrowing_speedups(self):
        reserved = "0"
        for seconds, expected, next_total in [("34.1", "gpt-6-luna", "14.1"),
                                               ("19", "gpt-6-luna", "14.1"),
                                               ("31", "gpt-6.2-sol", "14.1"),
                                               ("30.9", "gpt-6-luna", "25.0")]:
            plan = self.choose(*READY, "--forecast", "1", "0.7", "20", seconds,
                               "--batch-seconds", "100", reserved)
            self.assertEqual(plan["model"], expected)
            reserved = plan["next_reserved_seconds"]
            self.assertEqual(reserved, next_total)

    def test_single_job_uses_its_own_budget(self):
        plan = self.choose(*READY, "--forecast", "1", "0.75", "20", "25.1")
        self.assertEqual(plan["model"], "gpt-6.2-sol")

    def test_invalid_forecasts_fail_closed(self):
        for value in ("nan", "inf", "0", "-2", "1e300", "0.1/2"):
            r = self.invoke(*READY, "--forecast", "1", value, "40", "45")
            self.assertNotEqual(r.returncode, 0)
            self.assertEqual(r.stdout, "")
        self.assertNotEqual(self.invoke(*ELIGIBLE, "--batch-seconds", "100", "-1").returncode, 0)

    def test_bad_input_is_not_a_route(self):
        for flag in ("--sol-finish", "--launch"):
            result = self.invoke(flag)
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(result.stdout, "")
