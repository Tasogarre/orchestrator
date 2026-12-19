"""Exercise reviewed diagnosis without launching models or reading any account."""
from argparse import Namespace
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / "docs/examples/diagnosis.json"
RUN = [sys.executable, "-B", str(ROOT / "scripts/run_codex_agent.py")]
SOL, LUNA = "gpt-6.2-sol", "gpt-6-luna"


class ReviewedCLI(unittest.TestCase):
    def test_host_owns_permission_and_scope(self):
        for cmd, name, flags in [("diagnose", "diagnosis", ["--verified-source", "--triage"]),
                                 ("build", "build", ["--verified-independent"])]:
            base = RUN + [cmd, "--spec", str(EXAMPLE.with_name(name + ".json")), "--dry-run"]
            self.assertNotEqual(subprocess.run(base + flags, capture_output=True).returncode, 0)
            base.append("--review-booked")
            forecast = ["--forecast", "4", "2", "10", "11"]
            for extra, expected in [([], SOL), (["--direct"], SOL), (flags, LUNA),
                                    ([*flags, *forecast], SOL),
                                    ([*flags, *forecast, "--max-extra-seconds", "1"], LUNA)]:
                with self.subTest(command=cmd, flags=extra):
                    preview = json.loads(subprocess.check_output(base + extra))
                    self.assertEqual(preview["owner"]["model"], expected)
                    self.assertEqual(preview["review"], {"model": SOL, "effort": "high"})
                    self.assertEqual(preview["status"], "dry-run")
                    self.assertEqual(preview["service_tier"], "default")
                    self.assertEqual(preview["owner_schema"], expected == LUNA)

    def test_verified_source_alone_stays_direct(self):
        base = RUN + ["diagnose", "--spec", str(EXAMPLE), "--dry-run", "--review-booked"]
        for flags in (["--verified-source"], ["--verified-source", "--forecast", "4", "2", "10", "8"],
                      ["--triage"], ["--direct", "--triage"]):
            with self.subTest(flags=flags):
                plan = json.loads(subprocess.check_output(base + flags))
                self.assertEqual(plan["owner"]["model"], SOL)
                self.assertFalse(plan["owner_schema"])
        build = RUN + ["build", "--spec", str(EXAMPLE.with_name("build.json")), "--dry-run",
                       "--review-booked", "--verified-independent", "--triage"]
        self.assertNotEqual(subprocess.run(build, capture_output=True).returncode, 0)


with patch.object(sys, "path", [str(ROOT / "scripts")] + sys.path):
    import reviewed_diagnosis as diagnosis
    import build_host


def request(**overrides):
    options = dict(spec=str(EXAMPLE), review_booked=True, verified_source=True,
                   direct=False, dry_run=False, scratch=".", forecast=None)
    return Namespace(**{**options, **overrides})


GOOD = {"file": "framing.py", "line": 3, "cause": "Counts characters instead of bytes.",
        "check": "accent"}
FAILURE = {"value": [4, "636166c3a9"], "lines": [["framing.py", 3]]}


class DiagnosisContracts(unittest.TestCase):
    def setUp(self):
        self.job = diagnosis.load_job(EXAMPLE)

    def test_bad_scope_stops_before_a_session(self):
        for change in (
            dict(review_booked=True), dict(verified_source=True), dict(triage=True), dict(max_extra_seconds=5),
            dict(priority="fast"), dict(files={}), dict(files={"../x.py": "pass"}),
            dict(symptom=" "), dict(entrypoint="os.system"), dict(entrypoint="captions.send.run"),
            dict(files={"captions.py": "def invalid("}), dict(files={"captions.py": " "}),
            dict(checks={}), dict(checks={"x": {"args": {}, "expected": 0}}),
            dict(checks={"x": {"args": [], "expected": float("nan")}}),
        ):
            with self.subTest(keys=change.keys()), patch.object(Path, "read_text", return_value=json.dumps(
                    {**self.job, **change})), patch.object(diagnosis, "Host") as factory:
                with self.assertRaises(ValueError):
                    diagnosis.deliver(request())
                factory.assert_not_called()
        with patch.object(diagnosis, "Host") as factory:
            for kwargs in [dict(review_booked=False), dict(scratch=None), dict(max_extra_seconds="5"),
                           dict(forecast=["2", "nan", "5", "4"])]:
                with self.assertRaises(ValueError):
                    diagnosis.deliver(request(**kwargs))
            with patch.dict("os.environ", {"CODEX_ORCHESTRATOR_LUNA_MODEL": "custom"}):
                with self.assertRaises(ValueError):
                    diagnosis.deliver(request())
            factory.assert_not_called()

    def test_contradictory_checks_never_choose_a_model(self):
        self.job["checks"] = {
            "one": {"args": [{"a": True, "b": 1}], "expected": [1]},
            "two": {"args": [{"b": 1, "a": True}], "expected": [True]},
        }
        with patch.object(Path, "read_text", return_value=json.dumps(self.job)), \
                patch.object(diagnosis, "plan") as choose, self.assertRaisesRegex(ValueError, "conflict"):
            diagnosis.deliver(request(dry_run=True))
        choose.assert_not_called()
        self.job["checks"]["two"]["args"][0]["a"] = 1
        with patch.object(Path, "read_text", return_value=json.dumps(self.job)):
            self.assertEqual(diagnosis.load_job(EXAMPLE), self.job)

    def test_source_numbers_follow_python_newlines(self):
        self.job["files"]["framing.py"] = "# first\u2028still a comment\r\ndef frame(text):\r    return text\n"
        brief = diagnosis.contract(self.job)
        self.assertIn("3:     return text", brief)
        self.assertIsNone(diagnosis.report(json.dumps(dict(GOOD, line=4)), self.job))

    def test_only_literal_report_fields(self):
        for item in [dict(line=True), dict(line=0), dict(line=99), dict(file="other.py"),
                     dict(cause=" "), dict(check="absent"), dict(patch="x"), dict(check=[])]:
            self.assertIsNone(diagnosis.report(json.dumps({**GOOD, **item}), self.job))
        for text in ("[]", "null", "{}", '{"file": "bad", ' + json.dumps(GOOD)[1:],
                     json.dumps(GOOD) + "{}", "not JSON"):
            self.assertIsNone(diagnosis.report(text, self.job))
        self.assertEqual(diagnosis.report(json.dumps(GOOD), self.job), GOOD)

    def test_failed_execution_cannot_count_as_a_mismatch(self):
        for bad in [None, [], {"value": "missing lines"}, {"value": None, "lines": []}]:
            with patch.object(diagnosis, "run_isolated", return_value=bad), self.assertRaises(RuntimeError):
                diagnosis.reproduce(self.job, ".")
        self.assertFalse(diagnosis.same_json([True], [1]))
        self.assertFalse(diagnosis.same_json([1], [1.0]))
        self.assertTrue(diagnosis.same_json(None, None))

    def test_no_call_without_a_running_reproduction(self):
        with patch.object(diagnosis, "Host") as factory, patch.object(diagnosis, "verify_runtime"), \
                patch.object(diagnosis, "observe", side_effect=[
                    {"value": v["expected"]} for v in self.job["checks"].values()]):
            result = diagnosis.deliver(request())
        self.assertEqual(result["status"], "failed")
        factory.return_value.ask.assert_not_called()

    def test_runtime_and_output_budgets_stop_before_inference(self):
        for budget in ("CHECK_BYTES", "CHECK_SECONDS"):
            with self.subTest(budget=budget), patch.object(diagnosis, budget, 0), \
                    patch.object(diagnosis, "Host") as factory, patch.object(diagnosis, "verify_runtime"), \
                    patch.object(diagnosis, "observe", return_value=FAILURE):
                result = diagnosis.deliver(request())
                self.assertEqual(result["status"], "failed")
                self.assertIn("budget", result["error"])
                factory.return_value.ask.assert_not_called()

    def exercise(self, replies, replay=FAILURE, **options):
        with patch.object(diagnosis, "Host") as factory, patch.object(diagnosis, "verify_runtime"), \
                patch.object(diagnosis, "observe", side_effect=[
                    {"value": [2, "4869"], "lines": [["framing.py", 3]]}, FAILURE, replay]):
            host = factory.return_value
            host.receipts = []
            host.ask.side_effect = replies
            result = diagnosis.deliver(request(**options))
            self.assertIs(result["stages"], host.receipts)
            return result, host.ask.call_args_list

    def test_default_delivery_uses_sol_and_one_booked_reviewer(self):
        result, calls = self.exercise([json.dumps(GOOD)] * 2)
        self.assertEqual(result["status"], "reproduced")
        self.assertEqual([c.args[0]["model"] for c in calls], [SOL, SOL])
        self.assertIsNone(calls[0].kwargs["schema"])
        self.assertIn("first incorrect operation", calls[0].args[1])
        self.assertIn("sole independent reviewer", calls[1].args[1])

    def test_bad_first_answer_gets_one_report_only_repair(self):
        for initial in ("bad", json.dumps(dict(GOOD, check="plain")), json.dumps(dict(GOOD, line=2))):
            result, calls = self.exercise([initial, json.dumps(GOOD)], triage=True)
            self.assertEqual([c.args[0]["model"] for c in calls], [LUNA, SOL])
            self.assertEqual(set(calls[0].kwargs["schema"]["required"]), set(GOOD))
            self.assertFalse(calls[0].kwargs["schema"]["additionalProperties"])
            self.assertNotIn("schema", calls[1].kwargs)
            self.assertNotEqual(result["initial_check"], "passed")
            self.assertIn(result["initial_check"], calls[1].args[1])
            self.assertIn(json.dumps(result["initial"]), calls[1].args[1])
            self.assertEqual(result["report"], GOOD)
            self.assertEqual(result["status"], "reproduced")
            self.assertEqual(result["reproduction"]["observed"], FAILURE["value"])
            self.assertNotIn("files", result)

    def test_bad_review_and_unstable_replay_fail_closed(self):
        for owner, options in [(SOL, {}), (LUNA, {"triage": True})]:
            with self.subTest(owner=owner):
                for change in [dict(check="plain"), dict(line=2), dict(file="captions.py"), dict(cause="")]:
                    result, calls = self.exercise([json.dumps(GOOD), json.dumps(dict(GOOD, **change))], **options)
                    self.assertEqual([c.args[0]["model"] for c in calls], [owner, SOL])
                    self.assertEqual(result["status"], "failed")
                for replay in [dict(FAILURE, value=[5, "636166c3a9"]), dict(FAILURE, lines=[])]:
                    result, calls = self.exercise([json.dumps(GOOD)] * 2, replay, **options)
                    self.assertEqual([c.args[0]["model"] for c in calls], [owner, SOL])
                    self.assertEqual(result["status"], "failed")
                    self.assertIn("changed", result["error"])
                for replies in ([RuntimeError("owner failed")], [json.dumps(GOOD), "{}"],
                                [json.dumps(GOOD), RuntimeError("review failed")]):
                    result, calls = self.exercise(replies, **options)
                    self.assertEqual([c.args[0]["model"] for c in calls], [owner, SOL][:len(replies)])
                    self.assertEqual(result["status"], "failed")

    @unittest.skipUnless(sys.platform in ("linux", "darwin"), "driver requires POSIX resource limits")
    def test_trace_includes_import_time_faults(self):
        # Only these fixed test literals run the trace driver directly in CI.
        for source, line in [
            ("FACTOR = 2 - 1\ndef solve(x): return x * FACTOR", 1),
            ("def solve(x, factor=2 - 1):\n    return x * factor", 1),
            ("def scale(fn):\n    return lambda x: fn(x) * 1\n@scale\ndef solve(x): return x", 3),
        ]:
            with self.subTest(source=source):
                files = {"entry.py": "from scaling import solve", "scaling.py": source}
                trace = json.loads(subprocess.check_output(
                    [sys.executable, "-I", "-B", "-S", "-c", diagnosis._DRIVER],
                    input=json.dumps([files, "entry.solve", [3]]).encode(), timeout=10))
                self.assertEqual(trace["value"], 3)
                report = {"file": "scaling.py", "line": line, "check": "double",
                          "cause": "The scale factor is one instead of two."}
                self.assertEqual(diagnosis.check_report(report, {"double": trace}), "passed", trace)

    @unittest.skipUnless(sys.platform == "darwin" and Path(build_host.SANDBOX).is_file()
                         and str(Path(sys.executable).resolve()).startswith(("/usr/", "/Library/Developer/")),
                         "requires supported macOS sandbox and system Python")
    def test_real_sandbox_with_fake_model_responses(self):
        with tempfile.TemporaryDirectory() as scratch, patch.object(diagnosis, "Host") as factory:
            host = factory.return_value
            host.scratch = Path(scratch)
            host.ask.side_effect = [json.dumps(GOOD), json.dumps(GOOD)]
            result = diagnosis.deliver(request(scratch=scratch))
            self.assertEqual(result["status"], "reproduced", result.get("error"))
            self.assertEqual(result["reproduction"]["observed"], [4, "636166c3a9"])
            self.assertEqual(list(Path(scratch).iterdir()), [])
            self.job["files"]["framing.py"] = self.job["files"]["framing.py"].replace("len(text)", "len(payload)")
            with self.assertRaisesRegex(RuntimeError, "no check"):
                diagnosis.reproduce(self.job, host.scratch)
            self.job["files"]["captions.py"] = "def unused():\n    return 0\ndef send(x):\n    return None"
            sample = diagnosis.observe(self.job, "accent", host.scratch)
            self.assertEqual(sample, {"value": None, "lines": [
                ["captions.py", 1], ["captions.py", 3], ["captions.py", 4]]})
            for output in ["[{1: 0, '1': 1}]", "(1, 2)", "float('nan')"]:
                self.job["files"]["captions.py"] = "def send(x): return " + output
                with self.assertRaisesRegex(RuntimeError, "did not run"):
                    diagnosis.observe(self.job, "accent", host.scratch)
            self.job["files"]["captions.py"] = "import absent_module"
            with self.assertRaisesRegex(RuntimeError, "did not run"):
                diagnosis.reproduce(self.job, host.scratch)
