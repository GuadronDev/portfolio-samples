import unittest
from router import Step, Tool, execute


class RouterTests(unittest.TestCase):
    def setUp(self):
        self.calls = []
        self.read = Step('r', 'read', 'demo')
        self.write = Step('w', 'write', 'draft')
        self.tools = [Tool('read', False, self.record), Tool('write', True, self.record)]

    def record(self, payload):
        self.calls.append(payload)
        return 'simulated'

    def test_read_only(self):
        self.assertEqual(execute([self.read], self.tools)['status'], 'completed')
        self.assertEqual(self.calls, ['demo'])

    def test_preflight_blocks_unapproved_write(self):
        self.assertEqual(execute([self.read, self.write], self.tools)['reason'], 'approval required')
        self.assertEqual(self.calls, [])

    def test_exact_approval(self):
        self.assertEqual(execute([self.read, self.write], self.tools, [self.write])['status'], 'completed')
        self.assertEqual(self.calls, ['demo', 'draft'])

    def test_changed_payload_requires_approval(self):
        changed = Step('w', 'write', 'different draft')
        self.assertEqual(execute([changed], self.tools, [self.write])['reason'], 'approval required')
        self.assertEqual(self.calls, [])

    def test_missing_capability(self):
        self.assertEqual(execute([self.read, Step('x', 'unknown', 'demo')], self.tools)['reason'], 'missing capability')
        self.assertEqual(self.calls, [])

    def test_ambiguous_capability(self):
        self.assertEqual(execute([self.read], self.tools + self.tools)['reason'], 'ambiguous capability')

    def test_budget(self):
        self.assertEqual(execute([self.read, self.write], self.tools, max_steps=1)['reason'], 'step budget')

    def test_invalid_budget(self):
        self.assertEqual(execute([self.read], self.tools, max_steps=True)['reason'], 'invalid budget')

    def test_duplicate_step(self):
        self.assertEqual(execute([self.read, self.read], self.tools)['reason'], 'duplicate step')

    def test_invalid_step(self):
        self.assertEqual(execute([Step('', 'read', 'demo')], self.tools)['reason'], 'invalid step')

    def test_failure_stops_execution(self):
        def fail(payload):
            raise RuntimeError('not exposed')
        tools = [Tool('read', False, fail), self.tools[1]]
        result = execute([self.read, self.write], tools, [self.write])
        self.assertEqual(result['status'], 'failed')
        self.assertEqual(result['events'], [{'step': 'r', 'status': 'failed'}])
        self.assertEqual(self.calls, [])


if __name__ == '__main__':
    unittest.main()
