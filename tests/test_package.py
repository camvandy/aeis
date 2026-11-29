import hashlib
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
AGENTS = ROOT / 'plugins/aeis/com.github.copilot/agents'


class PackageTests(unittest.TestCase):
    def build(self, target, *extra):
        return subprocess.run([sys.executable, str(ROOT / 'scripts/package.py'), '--output', str(target), *extra],
                              capture_output=True, text=True)

    def test_reproducible_archives_and_checksums(self):
        with tempfile.TemporaryDirectory() as tmp:
            a, b = Path(tmp) / 'a', Path(tmp) / 'b'
            for target in (a, b):
                p = self.build(target)
                self.assertEqual(p.returncode, 0, p.stderr)
            self.assertEqual(sorted(p.name for p in a.iterdir()), sorted(p.name for p in b.iterdir()))
            for p in a.iterdir():
                self.assertEqual(p.read_bytes(), (b / p.name).read_bytes())
            for line in (a / 'SHA256SUMS.txt').read_text().splitlines():
                checksum, name = line.split('  ')
                self.assertEqual(hashlib.sha256((a / name).read_bytes()).hexdigest(), checksum)
                with zipfile.ZipFile(a / name) as z:
                    self.assertIsNone(z.testzip())
                    agent_paths = {n for n in z.namelist() if n.startswith('agents/')}
                    self.assertEqual(agent_paths, {f'agents/{p.name}' for p in AGENTS.iterdir()})
                    for profile in AGENTS.iterdir():
                        self.assertEqual(z.read(f'agents/{profile.name}'), profile.read_bytes())
                    self.assertEqual(z.read('LICENSE'), (ROOT / 'LICENSE').read_bytes())
                    if name.startswith('AEIS-Agents'):
                        self.assertEqual(set(z.namelist()), agent_paths | {'LICENSE'})
                    else:
                        self.assertIn('scripts/aeis.py', z.namelist())
                        self.assertIn('VERSION', z.namelist())
                        extracted = Path(tmp) / 'standalone'
                        z.extractall(extracted)
                        p = subprocess.run([sys.executable, str(extracted / 'scripts/aeis.py'), 'install', '--home', str(Path(tmp) / 'home')], capture_output=True, text=True)
                        self.assertEqual(p.returncode, 0, p.stderr)

    def test_mismatched_tag(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertNotEqual(self.build(tmp, '--tag', 'v999.0.0').returncode, 0)
