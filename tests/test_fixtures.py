from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1] / 'tests/fixtures'


def check(directory):
    return subprocess.run([sys.executable, '-B', '-m', 'unittest', '-v'], cwd=directory, capture_output=True, text=True)


class AcceptanceFixtureTests(unittest.TestCase):
    def test_policy_regression(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / 'policy'
            shutil.copytree(ROOT / 'policy', root)
            source = root / 'policy.py'
            with source.open('a') as f:
                f.write('\n# preserve this user comment\n')
            before = check(root)
            self.assertNotEqual(before.returncode, 0)
            self.assertIn('failures=3', before.stderr)
            source.write_text(source.read_text().replace('return settings.get(key) or default', 'value = settings.get(key)\n    return default if value is None else value'))
            after = check(root)
            self.assertEqual(after.returncode, 0, after.stderr)
            self.assertIn('Ran 6 tests', after.stderr)
            self.assertIn('# preserve this user comment', source.read_text())

    def test_contract_regression(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / 'contract'
            shutil.copytree(ROOT / 'contract', root)
            (root / 'producer.py').write_text('def encode_delay(seconds):\n    return {"delay_ms": seconds * 1000}\n')
            consumer = root / 'consumer.py'
            consumer.write_text('def decode_delay(record):\n    return record["delay_ms"]\n')
            before = check(root)
            self.assertNotEqual(before.returncode, 0)
            self.assertIn('failures=1', before.stderr)
            consumer.write_text('def decode_delay(record):\n    return record["delay_ms"] / 1000\n')
            after = check(root)
            self.assertEqual(after.returncode, 0, after.stderr)
            self.assertIn('Ran 3 tests', after.stderr)
