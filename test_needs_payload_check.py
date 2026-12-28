import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name('needs_payload_check.py')


class Check(unittest.TestCase):
    def test_cli(self):
        for data, rc, detail in [
            (b'Object', 1, b'Invalid JSON'),
            (b'{"result":"success","outputs":{}}', 1, b'top-level entry'),
            (b'{}', 1, b'non-empty'),
            (b'[]', 1, b'non-empty'),
            (b'{"build":{"outputs":{"secret":"CANARY_NEVER_PRINT"}}}', 1, b'top-level entry'),
            (b'{"lint":{"result":"failure"},"build":{"result":null}}', 0, b'expected shape'),
            (b'{"build-and_test":{"result":"success","outputs":{"secret":"CANARY_NEVER_PRINT"}}}', 0, b'expected shape'),
            (b'{"::error::DO_NOT_PRINT":{"result":"success"}}', 1, b'job ID'),
        ]:
            with self.subTest(data=data):
                run = subprocess.run([sys.executable, SCRIPT], input=data, capture_output=True)
                self.assertEqual(rc, run.returncode)
                combined = run.stdout + run.stderr
                self.assertIn(detail, combined)
                self.assertNotIn(b'Traceback', combined)
                self.assertNotIn(b'CANARY_NEVER_PRINT', combined)
                self.assertNotIn(b'DO_NOT_PRINT', combined)
