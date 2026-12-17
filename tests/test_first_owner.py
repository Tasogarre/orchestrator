"""The preflight decision uses only caller declarations and starts no models."""
import json
from pathlib import Path
import subprocess
import sys
import unittest


SELECTOR = Path(__file__).resolve().parents[1] / "scripts/first_owner.py"
ELIGIBLE = ["--work", "independent-build", "--priority", "cost",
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

    def test_missing_evidence_never_earns_a_handoff(self):
        for index in (0, 2, 4, 5, 6, 7):
            with self.subTest(index=index):
                args = ELIGIBLE[:index] + ELIGIBLE[index + (2 if index < 4 else 1):]
                plan = self.choose(*args)
                self.assertEqual((plan["model"], plan["effort"]), ("gpt-6.2-sol", "high"))
                self.assertEqual(plan["review_owner"], "harness" if index != 7 else None)

    def test_speed_or_shared_work_stays_direct(self):
        for key, value in [(1, "coupled"), (1, "review"), (3, "speed")]:
            args = ELIGIBLE.copy()
            args[key] = value
            self.assertEqual(self.choose(*args)["model"], "gpt-6.2-sol")
        self.assertIsNone(self.choose()["review_owner"])

    def test_bad_input_is_not_a_route(self):
        for flag in ("--sol-finish", "--launch"):
            result = self.invoke(flag)
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(result.stdout, "")
