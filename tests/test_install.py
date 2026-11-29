import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / 'scripts/aeis.py'
PROFILE = 'aeis-solver.agent.md'


class InstallerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.home = self.root / 'copilot home'
        self.target = self.home / 'agents'

    def run_cli(self, command, *args, expected=0, script=SCRIPT):
        p = subprocess.run([sys.executable, str(script), command, '--home', str(self.home), *map(str, args)],
                           capture_output=True, text=True)
        self.assertEqual(p.returncode, expected, p.stdout + p.stderr)
        return p

    def test_dry_run_creates_nothing(self):
        self.run_cli('install', '--dry-run')
        self.assertFalse(self.home.exists())

    def test_install_idempotence_uninstall_preserves_unrelated(self):
        self.target.mkdir(parents=True)
        extra = self.target / 'other.agent.md'
        extra.write_text('unrelated')
        self.run_cli('install')
        self.run_cli('doctor')
        self.run_cli('install')
        self.run_cli('update')
        self.run_cli('uninstall', '--dry-run')
        self.assertTrue((self.target / PROFILE).exists())
        self.run_cli('uninstall')
        self.assertEqual(list(self.target.iterdir()), [extra])
        self.assertEqual(extra.read_text(), 'unrelated')

    def test_unmanaged_conflict_preserved(self):
        self.target.mkdir(parents=True)
        (self.target / PROFILE).write_text('custom')
        self.run_cli('install', expected=2)
        self.assertEqual((self.target / PROFILE).read_text(), 'custom')
        self.assertEqual(len(list(self.target.iterdir())), 1)
        self.assertFalse((self.home / 'aeis-installations').exists())

    def test_modified_managed_file_blocks_mutations(self):
        self.run_cli('install')
        (self.target / PROFILE).write_text('edited')
        self.run_cli('doctor', expected=1)
        self.run_cli('update', expected=2)
        self.run_cli('uninstall', expected=2)
        self.assertEqual((self.target / PROFILE).read_text(), 'edited')
        self.assertEqual(len(list(self.target.iterdir())), 4)

    def test_versioned_update_and_rollback(self):
        self.run_cli('install')
        new = self.root / 'new'
        (new / 'scripts').mkdir(parents=True)
        shutil.copy2(SCRIPT, new / 'scripts/aeis.py')
        shutil.copytree(ROOT / 'plugins/aeis/com.github.copilot/agents', new / 'agents')
        (new / 'VERSION').write_text('1.0.1\n')
        with (new / 'agents' / PROFILE).open('a', encoding='utf-8') as f:
            f.write('\nSynthetic update for testing.\n')
        self.run_cli('update', script=new / 'scripts/aeis.py')
        self.assertIn('Synthetic update', (self.target / PROFILE).read_text(encoding='utf-8'))
        receipt = next((self.home / 'aeis-installations').glob('*.json'))
        self.assertEqual(json.loads(receipt.read_text())['version'], '1.0.1')
        self.run_cli('update')
        self.assertNotIn('Synthetic update', (self.target / PROFILE).read_text(encoding='utf-8'))

    def test_repo_install_only_four_files(self):
        repo = self.root / 'repo'
        repo.mkdir()
        subprocess.run(['git', 'init', '-q', str(repo)], check=True, capture_output=True)
        sentinel = repo / 'application.py'
        sentinel.write_text('pass\n')
        self.run_cli('init', '--repo', repo)
        self.assertEqual(len(list((repo / '.github/agents').iterdir())), 4)
        self.assertEqual(sentinel.read_text(), 'pass\n')
        self.assertFalse((repo / '.github/copilot').exists())
        self.run_cli('doctor', '--repo', repo)
        self.run_cli('uninstall', '--repo', repo)
        self.assertEqual(list((repo / '.github/agents').iterdir()), [])
        self.assertEqual(sentinel.read_text(), 'pass\n')

    def test_repo_must_be_root(self):
        repo = self.root / 'repo'
        repo.mkdir()
        subprocess.run(['git', 'init', '-q', str(repo)], check=True, capture_output=True)
        nested = repo / 'src'
        nested.mkdir()
        self.run_cli('init', '--repo', nested, expected=2)
        self.assertFalse((repo / '.github').exists())

    def test_symlink_conflict(self):
        self.target.mkdir(parents=True)
        external = self.root / 'external'
        external.write_text('do not modify')
        try:
            (self.target / PROFILE).symlink_to(external)
        except (OSError, NotImplementedError):
            self.skipTest('Symlink creation not supported by host')
        self.run_cli('install', expected=2)
        self.assertEqual(external.read_text(), 'do not modify')
