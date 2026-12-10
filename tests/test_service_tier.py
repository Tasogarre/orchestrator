"""Service-tier requests must survive both the launch and failure paths."""

import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from test_routes import runner


class ServiceTierTests(unittest.TestCase):
    def invoke(self, argv):
        args = runner.build_parser().parse_args(argv)
        stdout = io.StringIO()
        with contextlib.redirect_stdout(stdout):
            rc = args.handler(args)
        return rc, json.loads(stdout.getvalue())

    def test_supported_requests_and_legacy_command(self):
        raw = {"role": "worker", "cwd": ".", "prompt": "offline"}
        baseline = runner.command_for(runner.resolve_task(raw), "out")
        self.assertFalse(any(arg.startswith("service_tier=") for arg in baseline))
        for tier in (None, "default", "priority"):
            with self.subTest(tier=tier):
                task = runner.resolve_task(dict(raw, service_tier=tier))
                cmd = runner.command_for(task, "out")
                if tier is not None:
                    value = f'service_tier="{tier}"'
                    self.assertEqual(cmd.count(value), 1)
                    i = cmd.index(value)
                    self.assertEqual(cmd[i - 1], "-c")
                    del cmd[i - 1:i + 1]
                self.assertEqual(cmd, baseline)

    def test_programmatic_task_cannot_launch_an_invalid_tier(self):
        task = runner.resolve_task({"role": "worker", "cwd": ".", "prompt": "offline"})
        task.service_tier = "unsupported"
        with patch.object(runner.subprocess, "Popen") as launch:
            with self.assertRaisesRegex(ValueError, "service_tier"):
                runner.execute(task)
            launch.assert_not_called()

    def test_single_cli_failures_retain_the_request(self):
        with tempfile.TemporaryDirectory() as d:
            argv = ["run", "--cwd", d, "--role", "terra-worker", "--prompt", "offline"]
            log = str(Path(d) / "result")
            for tier in ("priority", "default", None):
                flags = ["--service-tier", tier] if tier else []
                with self.subTest(tier=tier), patch.object(runner.subprocess, "Popen",
                                                          side_effect=FileNotFoundError) as launch:
                    rc, receipt = self.invoke(argv + flags + ["--output", log, "--log", log])
                    self.assertEqual(rc, 2)
                    launch.assert_not_called()
                    self.assertEqual(receipt["requested_service_tier"], tier)
                    self.assertFalse(Path(log).exists())
                    rc, receipt = self.invoke(argv + flags)
                    self.assertEqual(rc, 2)
                    self.assertEqual(receipt["requested_service_tier"], tier)
                    launch.assert_called_once()

    def test_batch_validation_and_failed_launches(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "jobs.json"
            argv = ["batch", "--spec", str(path), "--max-concurrency", "1"]
            base = {"role": "reviewer", "cwd": d, "prompt": "offline"}
            for value in (True, "", "fast", [], {}):
                path.write_text(json.dumps([base, dict(base, service_tier=value)]))
                with self.subTest(value=value), patch.object(runner, "execute") as execute:
                    with self.assertRaisesRegex(ValueError, "service_tier"):
                        self.invoke(argv)
                    execute.assert_not_called()
            rows = [dict(base, service_tier="default"), dict(base, service_tier="priority"),
                    dict(base, service_tier=None), base]
            path.write_text(json.dumps({"tasks": rows}))
            for flags, expected in [(["--dry-run"], 0), ([], 1)]:
                with patch.object(runner.subprocess, "Popen", side_effect=FileNotFoundError):
                    rc, receipt = self.invoke(argv + flags)
                self.assertEqual(rc, expected)
                self.assertEqual([r["requested_service_tier"] for r in receipt["results"]],
                                 ["default", "priority", None, None])

    def test_ordinary_completed_run_records_only_the_requested_tier(self):
        with tempfile.TemporaryDirectory() as d:
            dest = Path(d) / "out"
            dest.write_text("done")
            argv = ["run", "--cwd", d, "--role", "worker", "--prompt", "offline",
                    "--output", str(dest), "--service-tier", "default"]
            with patch.object(runner.subprocess, "Popen") as popen:
                proc = popen.return_value
                proc.communicate.return_value = ("", "")
                proc.returncode = 0
                rc, receipt = self.invoke(argv)
            self.assertEqual(rc, 0)
            self.assertEqual(receipt["requested_service_tier"], "default")
            self.assertNotIn("served_service_tier", receipt)
