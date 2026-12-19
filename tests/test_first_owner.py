"""Exercise the offline recommendation through its public entry point."""
import json
from pathlib import Path
import subprocess
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1]
SELECTOR = ROOT / "scripts/first_owner.py"
READY = ["--work", "independent-build", "--settled", "--checks", "--luna-ready",
         "--sol-finish-booked"]
MATCH = READY + ["--matches-panel"]
SOL = "gpt-6.2-sol"
LUNA = "gpt-6-luna"


DIAGNOSIS = ["--work", "diagnosis", "--verified-source", *READY[2:]]
TRIAGE = DIAGNOSIS + ["--triage"]


class FirstOwnerTests(unittest.TestCase):
    def invoke(self, *args):
        return subprocess.run([sys.executable, str(SELECTOR), *args],
                              capture_output=True, text=True)

    def choose(self, *args):
        result = self.invoke(*args)
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def test_one_owner_with_a_real_finish(self):
        plan = self.choose(*MATCH)
        evidence = json.loads((ROOT / "docs/results.json").read_text())["paired_builds"]
        self.assertEqual((plan["model"], plan["effort"]), (LUNA, evidence["effort"]))
        self.assertEqual(plan["review_owner"], "harness")
        self.assertEqual(plan, self.choose(*MATCH, "--priority", "cost"))

    def test_dry_run_previews_model_and_effort_only(self):
        plan = self.choose(*MATCH)
        output = subprocess.check_output([
            sys.executable, str(ROOT / "scripts/run_codex_agent.py"), "run",
            "--role", "worker", "--effort", plan["effort"],
            "--service-tier", "default", "--review-owner", plan["review_owner"],
            "--cwd", str(ROOT), "--prompt", "Implement the four modules.", "--dry-run",
        ], text=True)
        request = json.loads(output)
        self.assertEqual(request["status"], "dry-run")
        self.assertEqual(request["model"], plan["model"])
        self.assertIn('model_reasoning_effort="low"', request["command"])
        self.assertIn('service_tier="default"', request["command"])
        self.assertIn("external harness", request["review_handoff"])
        self.assertEqual(request["sandbox"], "workspace-write")

    def test_missing_evidence_never_earns_a_handoff(self):
        for missing in ["--work", *MATCH[2:]]:
            with self.subTest(missing=missing):
                args = MATCH[2:] if missing == "--work" else [a for a in MATCH if a != missing]
                plan = self.choose(*args)
                self.assertEqual((plan["model"], plan["effort"]), (SOL, "high"))
                self.assertEqual(plan["review_owner"], None if missing == "--sol-finish-booked" else "harness")

    def test_repository_repair_cannot_qualify_as_a_small_build(self):
        plan = self.choose("--work", "repository-repair", *MATCH[2:],
                           "--forecast", "20", "10", "800", "500")
        self.assertEqual((plan["model"], plan["effort"]), (SOL, "high"))
        self.assertIn("repository", plan["reason"])
        self.assertEqual(plan["review_owner"], "harness")
        self.assertIsNone(self.choose("--work", "repository-repair")["review_owner"])

    def test_speed_or_shared_work_stays_direct(self):
        for work in ("coupled", "review"):
            self.assertEqual(self.choose("--work", work, *MATCH[2:])["model"], SOL)
        self.assertEqual(self.choose(*MATCH, "--priority", "speed")["model"], SOL)
        self.assertIsNone(self.choose()["review_owner"])

    def test_legacy_predictions_cannot_prove_a_match(self):
        plan = self.choose(*READY, "--forecast", "10", "1", "20", "1",
                           "--batch-seconds", "60", "3")
        self.assertEqual(plan["model"], SOL)
        self.assertEqual(plan["next_reserved_seconds"], "3")

    def test_local_measurements_can_veto_the_panel(self):
        for cost, seconds, owner in [
            ("1", "10", SOL), ("1.01", "9", SOL), ("0.5", "10.01", SOL),
            ("0.99", "10", LUNA), ("0.5", "9", LUNA),
        ]:
            with self.subTest(cost=cost, seconds=seconds):
                plan = self.choose(*MATCH, "--forecast", "1", cost, "10", seconds)
                self.assertEqual(plan["model"], owner)

    def test_no_borrowing_from_other_jobs(self):
        for seconds, owner in [("10", LUNA), ("11", SOL)]:
            plan = self.choose(*MATCH, "--forecast", "1", "0.5", "10", seconds,
                               "--batch-seconds", "100", "2.5")
            self.assertEqual(plan["model"], owner)
            self.assertEqual(plan["next_reserved_seconds"], "2.5")
        self.assertEqual(self.choose(*MATCH, "--forecast", "1", "0.5", "10", "8",
                                     "--batch-seconds", "9", "0")["model"], SOL)

    def test_invalid_values_fail_closed(self):
        for value in ("nan", "inf", "0", "-2", "1e300", "0.1/2"):
            self.assertNotEqual(self.invoke(*MATCH, "--forecast", "1", value, "40", "45").returncode, 0)
        self.assertNotEqual(self.invoke(*MATCH, "--batch-seconds", "100", "-1").returncode, 0)

    def test_exact_diagnosis_stays_direct_even_with_a_saving(self):
        for extra in ([], ["--forecast", "10", "1", "12", "2"],
                      ["--forecast", "10", "1", "12", "13", "--max-extra-seconds", "1"]):
            with self.subTest(extra=extra):
                plan = self.choose(*DIAGNOSIS, *extra)
                self.assertEqual((plan["model"], plan["effort"]), (SOL, "high"))
                self.assertIn("exact", plan["reason"])
                self.assertNotIn("extra_seconds", plan)

    def test_triage_is_only_for_diagnosis(self):
        for args in (MATCH, ["--work", "repository-repair"], []):
            self.assertNotEqual(self.invoke(*args, "--triage").returncode, 0)

    def test_diagnosis_requires_its_own_host_confirmation(self):
        self.assertEqual(self.choose(*TRIAGE)["model"], LUNA)
        for flag in TRIAGE[2:]:
            args = [s for s in TRIAGE if s != flag]
            with self.subTest(flag=flag):
                plan = self.choose(*args)
                self.assertEqual(plan["model"], SOL)
                self.assertEqual(plan["review_owner"], None if flag == "--sol-finish-booked" else "harness")
        self.assertEqual(self.choose("--work", "diagnosis", "--triage", *MATCH[2:])["model"], SOL)
        self.assertEqual(self.choose(*READY, "--verified-source")["model"], SOL)
        self.assertEqual(self.choose(*TRIAGE, "--priority", "speed")["model"], SOL)

    def test_only_a_measured_affordable_delay_can_be_authorised(self):
        for job in (MATCH, TRIAGE):
            forecast = ["--forecast", "10", "7", "20", "21.1"]
            consent = ["--max-extra-seconds", "1.1"]
            self.assertEqual(self.choose(*job, *forecast)["model"], SOL)
            self.assertEqual(self.choose(*job, *forecast, "--max-extra-seconds", "1.099")["model"], SOL)
            approved = self.choose(*job, *forecast, *consent)
            self.assertEqual(approved["model"], LUNA)
            self.assertEqual(approved["extra_seconds"], "1.1")
            self.assertEqual(self.choose(*job, *forecast, *consent, "--priority", "speed")["model"], SOL)
            self.assertEqual(self.choose(*job, "--forecast", "7", "7", "20", "21", *consent)["model"], SOL)
            self.assertNotEqual(self.invoke(*job, *consent).returncode, 0)
            for amount in ("-1", "inf", "NaN"):
                self.assertNotEqual(self.invoke(*job, *forecast, "--max-extra-seconds", amount).returncode, 0)
        for work in ("repository-repair", "coupled", "review"):
            self.assertEqual(self.choose("--work", work, *DIAGNOSIS[2:], *forecast, *consent)["model"], SOL)

    def test_bad_input_is_not_a_route(self):
        for flag in ("--sol-finish", "--launch", "--matches"):
            result = self.invoke(flag)
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(result.stdout, "")
