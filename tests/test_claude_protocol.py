"""Offline checks for the session roles and the frozen Claude comparison."""

import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class ClaudeProtocolTests(unittest.TestCase):
    def test_exact_session_roles_and_frozen_definition(self):
        path = ROOT / "agents/claude-5.5.json"
        agents = json.loads(path.read_bytes())
        self.assertEqual({name: (a["model"], a["effort"]) for name, a in agents.items()}, {
            "bounded-owner": ("claude-haiku-5-5", "medium"),
            "implementation-owner": ("claude-sonnet-5-5", "high"),
            "capable-finisher": ("claude-opus-5-5", "high"),
        })
        for a in agents.values():
            self.assertEqual(set(a["tools"]), {"Read", "Glob", "Grep", "Edit", "Write", "Bash"})
            self.assertNotIn("permissionMode", a)
        protocol = json.loads((ROOT / "docs/claude-confirmation.json").read_bytes())
        self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(),
                         protocol["role_definitions_sha256"])

    def test_panel_verifier_rejects_an_unrecognised_packet(self):
        with tempfile.TemporaryDirectory() as path:
            case = Path(path) / "case"
            case.mkdir()
            (case / "TASK.md").write_text("Different bytes")
            proc = subprocess.run([sys.executable, str(ROOT / "scripts/verify_claude_panel.py"), path],
                                  text=True, capture_output=True, check=False)
        self.assertEqual(proc.returncode, 1)
        self.assertIn("case packet mismatch", proc.stderr)

    def test_matched_blocks_and_finishing_obligations(self):
        protocol = json.loads((ROOT / "docs/claude-confirmation.json").read_bytes())
        cases = protocol["cases"]
        self.assertEqual(len(cases), 9)
        self.assertEqual(len(set(cases.values())), 9)
        for digest in cases.values():
            self.assertRegex(digest, r"^[0-9a-f]{64}$")
        blocks = protocol["blocks"]
        self.assertEqual(len(blocks), 27)
        self.assertEqual({(b["task"], b["repeat"]) for b in blocks},
                         {(task, rep) for task in cases for rep in (1, 2, 3)})
        for block in blocks:
            self.assertCountEqual(block["order"], ["haiku", "sonnet", "opus", "policy"])
            self.assertEqual(block["independent_finish"], block["repeat"] == 1)
