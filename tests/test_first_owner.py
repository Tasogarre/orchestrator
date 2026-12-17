"""The preflight decision uses only caller declarations and starts no models."""
import json
from pathlib import Path
import subprocess
import sys
import unittest


SELECTOR = Path(__file__).resolve().parents[1] / "scripts/first_owner.py"
ELIGIBLE = ["--work", "independent-build",
            "--settled", "--checks", "--luna-ready", "--sol-finish-booked"]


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
        for missing in ["--work", *ELIGIBLE[2:]]:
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

    def test_bad_input_is_not_a_route(self):
        for flag in ("--sol-finish", "--launch"):
            result = self.invoke(flag)
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(result.stdout, "")
