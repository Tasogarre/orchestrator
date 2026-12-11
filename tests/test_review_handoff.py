"""Verify review ownership in the prompt delivered to the child process."""

import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from test_routes import runner


class ReviewHandoffTests(unittest.TestCase):
    def invoke(self, argv):
        args = runner.build_parser().parse_args(argv)
        stdout = io.StringIO()
        with contextlib.redirect_stdout(stdout):
            status = args.handler(args)
        return status, json.loads(stdout.getvalue())

    def test_run_sends_the_same_handoff_shown_in_dry_run(self):
        with tempfile.TemporaryDirectory() as cwd:
            output = Path(cwd) / "result"
            output.write_text("done")
            for owner, phrase in (("parent", "The parent will assess"),
                                  ("harness", "The external harness will run a fresh GPT-6.2 Sol High"),
                                  ("finisher", "You are the assigned independent reviewer")):
                argv = ["run", "--role", "complex-worker", "--cwd", cwd, "--output", str(output),
                        "--review-owner", owner, "--prompt", "Check delivery."]
                with self.subTest(owner=owner), patch.object(runner.subprocess, "Popen") as launch:
                    status, preview = self.invoke(argv + ["--dry-run"])
                    self.assertEqual(status, 0)
                    launch.assert_not_called()
                    launch.return_value.communicate.return_value = ("", "")
                    launch.return_value.returncode = 0
                    self.assertEqual(self.invoke(argv)[0], 0)
                    launch.assert_called_once()
                    stdin = launch.return_value.communicate.call_args.args[0]
                    self.assertIn(phrase, preview["review_handoff"])
                    self.assertIn("Check delivery.", stdin)
                    self.assertEqual(stdin.count(preview["review_handoff"]), 1)

    def test_batch_resolves_each_job_and_rejects_invalid_ownership_before_launch(self):
        with tempfile.TemporaryDirectory() as cwd:
            spec = Path(cwd) / "tasks.json"
            argv = ["batch", "--spec", str(spec), "--max-concurrency", "1"]
            rows = [{"id": str(i), "cwd": cwd, "role": role, "prompt": "Verify."}
                    for i, role in enumerate(("worker", "reviewer", "critical-reviewer", "terra-worker"))]
            rows[1]["review_owner"] = None
            rows[-1]["review_owner"] = "harness"
            spec.write_text(json.dumps(rows))
            status, preview = self.invoke(argv + ["--dry-run"])
            self.assertEqual(status, 0)
            msgs = [r["review_handoff"] for r in preview["results"]]
            self.assertIn("The parent will assess", msgs[0])
            self.assertIn("takes precedence", msgs[0])
            self.assertIn("assigned independent reviewer", msgs[1])
            self.assertEqual(msgs[1], msgs[2])
            self.assertIn("external harness", msgs[3])
            rows[-1]["review_owner"] = "unconfirmed"
            spec.write_text(json.dumps(rows))
            with patch.object(runner, "execute") as launch, self.assertRaisesRegex(ValueError, "review_owner"):
                self.invoke(argv)
            launch.assert_not_called()
