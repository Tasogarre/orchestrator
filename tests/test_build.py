"""Offline contracts for pre-launch jobs. No subscription calls."""
from argparse import Namespace
import io
import json
import os
import time
from unittest.mock import Mock, patch
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / 'docs/examples/build.json'
RUN = [sys.executable, str(ROOT / 'scripts/run_codex_agent.py'), 'build']


class BuildCLI(unittest.TestCase):
    def test_launch_plan_without_network(self):
        data = subprocess.check_output(RUN + ['--spec', str(EXAMPLE), '--dry-run',
                                             '--review-booked', '--verified-independent'])
        plan = json.loads(data)
        self.assertEqual(plan['status'], 'dry-run')
        self.assertEqual(plan['owner']['model'], 'gpt-6-luna')
        self.assertEqual(plan['review']['model'], 'gpt-6.2-sol')

    def test_sol_vetoes_and_external_review_authority(self):
        base = RUN + ['--spec', str(EXAMPLE), '--dry-run']
        self.assertNotEqual(subprocess.run(base, capture_output=True).returncode, 0)
        for flags in ([], ['--direct'],
                      ['--verified-independent', '--forecast', '5', '6', '10', '9'],
                      ['--verified-independent', '--forecast', '5', '4', '10', '11']):
            with self.subTest(flags=flags):
                data = json.loads(subprocess.check_output(base + ['--review-booked'] + flags))
                self.assertEqual(data['owner']['model'], 'gpt-6.2-sol')
                self.assertEqual(data['review']['effort'], 'high')


with patch.object(sys, 'path', [str(ROOT / 'scripts')] + sys.path):
    import reviewed_build as build
    import build_host as host


def request():
    return Namespace(spec=str(EXAMPLE), review_booked=True, verified_independent=True,
                     direct=False, dry_run=False, scratch='.', forecast=None)


class BuildContracts(unittest.TestCase):
    def test_invalid_jobs_never_reach_the_host(self):
        for mutate in [
            lambda j: j.update(review_booked=True),
            lambda j: j.update(project='repo'),
            lambda j: j.update(priority='invalid'),
            lambda j: j['modules'].pop(),
            lambda j: j['modules'][0].update(dependencies=['evens']),
            lambda j: j['modules'][0].update(name='../file'),
            lambda j: j['modules'][0].update(name='evens'),
            lambda j: j['modules'][0].update(contract=''),
            lambda j: j['modules'][0].update(examples=[[[], []]]),
            lambda j: j['modules'][0].update(examples=[[[], []], [[True], [1]]]),
            lambda j: j['modules'][0].update(examples=[[[], []], [[1], [0]], [[1], [1]]]),
        ]:
            data = json.loads(EXAMPLE.read_text())
            mutate(data)
            with patch.object(Path, 'read_text', return_value=json.dumps(data)), \
                    patch.object(build, 'Host') as runtime, self.assertRaises(ValueError):
                build.deliver(request())
            runtime.assert_not_called()
        with self.assertRaises(ValueError):
            json.loads('{"a":1,"a":2}', object_pairs_hook=build.unique)

    def test_urgency_and_overrides(self):
        data = build.load_job(EXAMPLE)
        data['priority'] = 'speed'
        self.assertEqual(build.plan(request(), data)['owner']['model'], 'gpt-6.2-sol')
        with patch.dict('os.environ', {'CODEX_ORCHESTRATOR_SOL_MODEL': 'other'}):
            with self.assertRaises(ValueError):
                build.plan(request(), data)

    def test_submissions_are_scoped_and_complete(self):
        src = 'def solve(xs): return xs'
        for payload in ('bad', '{}', '{"files":[]}', '{"files":{}}',
                        json.dumps({'files': {'other.py': src}}),
                        json.dumps({'files': {'ok.py': 'def solve('}})):
            self.assertIsNone(build.submission(payload, {'ok.py'}))
        self.assertEqual(build.submission('{"files":{}}', {'ok.py'}, {'ok.py': src}), {'ok.py': src})
        self.assertIsNone(build.submission('{"files":{"extra.py":"pass"}}', {'ok.py'}, {'ok.py': src}))

    def test_owner_precedes_one_fresh_review_and_final_check(self):
        items = {m['name'] + '.py': 'def solve(xs): return []'
                 for m in build.load_job(EXAMPLE)['modules']}
        patch_file = {'rises.py': 'def solve(xs): return [2,4]'}
        with patch.object(build, 'Host') as factory, patch.object(build, 'verify_runtime'), \
                patch.object(build, 'check_files', side_effect=['wrong order', 'passed']) as checks:
            ask = factory.return_value.ask
            ask.side_effect = [json.dumps({'files': items}), json.dumps({'files': patch_file})]
            r = build.deliver(request())
        self.assertEqual([call.args[0]['model'] for call in ask.call_args_list],
                         ['gpt-6-luna', 'gpt-6.2-sol'])
        schema = ask.call_args_list[0].kwargs["schema"]
        self.assertFalse(schema["additionalProperties"])
        self.assertEqual(set(schema["properties"]["files"]["required"]), set(items))
        self.assertFalse(schema["properties"]["files"]["additionalProperties"])
        self.assertNotIn("schema", ask.call_args_list[1].kwargs)
        self.assertIn('wrong order', ask.call_args_list[1].args[1])
        self.assertIn(json.dumps(items), ask.call_args_list[1].args[1])
        self.assertEqual(checks.call_count, 2)
        self.assertEqual(r['files'], {**items, **patch_file})
        self.assertEqual(r['initial'], items)
        self.assertEqual(r['status'], 'verified')

    def test_invalid_reviewer_cannot_pass_and_start_failure_cannot_retry(self):
        with patch.object(build, 'Host') as factory, patch.object(build, 'verify_runtime'):
            ask = factory.return_value.ask
            ask.side_effect = ['invalid', '{"files":{}}']
            self.assertEqual(build.deliver(request())['status'], 'failed')
            self.assertEqual(ask.call_count, 2)
            ask.reset_mock()
            ask.side_effect = RuntimeError('identity mismatch')
            result = build.deliver(request())
            self.assertEqual(ask.call_count, 1)
            self.assertEqual(result['status'], 'failed')

    def test_turn_schema_only_on_the_requested_turn(self):
        runtime = host.Host.__new__(host.Host)
        runtime.receipts = []
        runtime.executable = runtime.auth = ROOT
        for schema, failure in [({"type": "object"}, False), (None, False), (None, True)]:
            def allowance(session, number):
                if failure and number == 6:
                    host.check_allowance(None, None)

            runtime.allowance = allowance
            session = Mock(thread_id=None, turn_id=None)
            session.wait.return_value = "answer"
            settings = dict(model="gpt-6-luna", modelProvider="openai", serviceTier="default",
                            reasoningEffort="low", thread={"id": "thread"})
            session.rpc.side_effect = [{}, {"account": {"type": "chatgpt", "planType": "pro"}},
                                       settings, {"turn": {"id": "turn"}}]
            route = {"model": "gpt-6-luna", "effort": "low"}
            def fake_session(proc, receipt, deadline):
                receipt["requests"].append({"totalTokens": 1})
                return session
            with tempfile.TemporaryDirectory() as scratch, patch.object(host, "Session", fake_session), \
                    patch.object(host, "start_command", return_value=([], {})), \
                    patch.object(host.subprocess, "Popen"):
                runtime.scratch = Path(scratch)
                if failure:
                    with self.assertRaises(RuntimeError):
                        runtime.ask(route, "test", schema=schema)
                    self.assertFalse(runtime.receipts[-1]["complete"])
                    self.assertEqual(runtime.receipts[-1]["requests"], [{"totalTokens": 1}])
                    continue
                self.assertEqual(runtime.ask(route, "test", schema=schema), "answer")
            receipt = runtime.receipts[-1]
            self.assertTrue(receipt["complete"])
            _, method, params = session.rpc.call_args.args
            self.assertEqual(method, "turn/start")
            self.assertEqual(receipt["schema_requested"], schema is not None)
            self.assertEqual("outputSchema" in params, schema is not None)
            self.assertEqual(params.get("outputSchema"), schema)
            self.assertNotIn("outputSchema", session.rpc.call_args_list[2].args[2])

    def test_allowance_and_balance_stop_conditions(self):
        limits = dict(planType='pro', limitId='codex', credits={'balance': '10'},
                      primary={'usedPercent': 10})
        data = dict(ordinaryUsageAllowed=True, accountId='user', rateLimits=limits,
                    rateLimitsByLimitId={'codex': limits})
        self.assertEqual(host.check_allowance(data, None), ('user', '10'))
        for change in [dict(rateLimits=True), dict(ordinaryUsageAllowed=False), dict(rateLimits={}),
                       dict(rateLimitsByLimitId={'codex': {'primary': {'usedPercent': 65}}})]:
            with self.assertRaises(RuntimeError):
                host.check_allowance({**data, **change}, ('user', '10'))
        with self.assertRaises(RuntimeError):
            host.check_allowance(data, ('user', '11'))
        with self.assertRaises(RuntimeError):
            host.check_allowance(data, ('other', '10'))
        with self.assertRaises(RuntimeError):
            host.check_allowance(dict(data, rateLimitsByLimitId={'other': limits}), None)
        for n in (65, 100):
            over = dict(limits, primary={'usedPercent': n})
            for by_id in ({'codex': limits}, {'codex': over}):
                with self.assertRaises(RuntimeError):
                    host.check_allowance(dict(data, rateLimits=over, rateLimitsByLimitId=by_id), None)

    def test_usage_is_counted_once_and_inconsistent_receipts_fail(self):
        row = dict(inputTokens=12, cachedInputTokens=10, outputTokens=5,
                   reasoningOutputTokens=1, totalTokens=17)
        r = {'requests': []}
        for _ in range(2):
            host.usage_event({'total': row, 'last': row}, r)
        self.assertEqual(len(r['requests']), 1)
        host.usage_event({'total': {k: 2*v for k,v in row.items()}, 'last': row}, r)
        self.assertEqual(r['usage']['totalTokens'], 34)
        with self.assertRaises(RuntimeError):
            host.usage_event({'total': row, 'last': row}, r)


class ProtocolTests(unittest.TestCase):
    def events(self, thread='a', turn='b', phase='final_answer'):
        item = dict(type='agentMessage', text='{"files":{}}', phase=phase)
        yield dict(method='item/completed', params=dict(threadId=thread, turnId=turn, item=item))
        yield dict(method='turn/completed', params=dict(threadId='a', turn=dict(id='b', status='completed')))

    def session(self, *events):
        proc = Namespace(stdout=io.StringIO(''.join(json.dumps(e) + '\n' for e in events)))
        session = host.Session(proc, {'requests': []}, time.monotonic() + 2)
        session.thread_id, session.turn_id = 'a', 'b'
        return session

    def test_mismatched_or_partial_answers_never_count_as_review(self):
        self.assertEqual(self.session(*self.events()).wait(None), '{"files":{}}')
        for wrong in (dict(thread='x'), dict(turn='z'), dict(phase='commentary'),
                      dict(phase='partial_answer'), dict(phase=None)):
            with self.subTest(wrong=wrong), self.assertRaises(RuntimeError):
                self.session(*self.events(**wrong)).wait(None)

    def test_tool_or_reroute_events_stop_the_host(self):
        for event in [dict(method='model/rerouted'),
                      dict(method='item/started', params=dict(threadId='a', turnId='b',
                                                              item=dict(type='commandExecution')))]:
            with self.assertRaises(RuntimeError):
                self.session(event).wait(None)

    @unittest.skipUnless(os.name == 'posix', 'Unix pipe backpressure')
    def test_deadline_includes_blocked_send(self):
        fd, writer = os.pipe()
        with os.fdopen(fd, 'rb'), os.fdopen(writer, 'w') as pipe:
            session = self.session()
            session.process.stdin = pipe
            session.deadline = time.monotonic() + 0.05
            with self.assertRaises(TimeoutError):
                session.send(large='z' * 1000000)
