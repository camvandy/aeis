import json
from pathlib import Path
import re
import unittest
import yaml

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / 'plugins/aeis'
AGENTS = PLUGIN / 'com.github.copilot/agents'
EXPECTED = {
    'orchestrator': {'read', 'search', 'agent'},
    'solver': {'read', 'search', 'web', 'github/get_file_contents', 'github/pull_request_read'},
    'critic': {'read', 'search', 'github/pull_request_read'},
    'builder': {'read', 'search', 'edit', 'execute'},
}


class ProfileTests(unittest.TestCase):
    def test_inventory(self):
        self.assertEqual({p.name for p in AGENTS.iterdir()}, {f'aeis-{r}.agent.md' for r in EXPECTED})

    def test_permissions_and_roles(self):
        for role, tools in EXPECTED.items():
            with self.subTest(role=role):
                text = (AGENTS / f'aeis-{role}.agent.md').read_text(encoding='utf-8')
                front = re.match(r'\A---\n(.*?)\n---\n', text, re.S)
                self.assertIsNotNone(front)
                meta = yaml.safe_load(front.group(1))
                self.assertEqual(meta['name'], f'AEIS {role.title()}')
                self.assertEqual(meta['target'], 'github-copilot')
                self.assertEqual(meta['model'], 'claude-opus-5.5')
                self.assertEqual(meta['reasoning-effort'], 'medium')
                self.assertIs(meta['user-invocable'], role == 'orchestrator')
                self.assertIs(meta['strict-tools-list'], True)
                self.assertEqual(set(meta['tools']), tools)
                self.assertEqual(len(meta['tools']), len(tools))
                if role == 'orchestrator':
                    self.assertIs(meta['disable-model-invocation'], True)
                    for specialist in ('Solver', 'Critic', 'Builder'):
                        self.assertIn('AEIS ' + specialist, text)

    def test_manifest_contract(self):
        # Focused local contract checks, not full upstream schema validation.
        manifest = json.loads((PLUGIN / 'plugin.json').read_text(encoding='utf-8'))
        self.assertEqual(set(manifest), {'$schema', 'name', 'description', 'version', 'author', 'repository', 'homepage',
                                         'license', 'keywords'})
        self.assertEqual(manifest['$schema'], 'https://agent-plugins.org/schemas/1.0.0/plugin.schema.json')
        self.assertEqual(manifest['name'], 'aeis')
        self.assertRegex(manifest['version'], r'^\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?$')
        self.assertTrue(manifest['description'])
        self.assertEqual(manifest['author'], {'name': 'camvandy'})
        self.assertEqual(manifest['license'], 'MIT')
        self.assertTrue(manifest['keywords'])
        self.assertTrue(all(isinstance(k, str) and k for k in manifest['keywords']))
        self.assertEqual({p.relative_to(PLUGIN).as_posix() for p in PLUGIN.rglob('*') if p.is_file()},
                         {'plugin.json'} | {f'com.github.copilot/agents/aeis-{role}.agent.md' for role in EXPECTED})

    def test_catalog_and_repository_settings(self):
        catalog = json.loads((ROOT / '.github/plugin/marketplace.json').read_text(encoding='utf-8'))
        manifest = json.loads((PLUGIN / 'plugin.json').read_text(encoding='utf-8'))
        self.assertEqual(catalog['name'], 'camvandy-tools')
        self.assertEqual(catalog['owner']['name'], 'camvandy')
        self.assertEqual(len(catalog['plugins']), 1)
        entry = catalog['plugins'][0]
        self.assertEqual(entry['name'], manifest['name'])
        self.assertEqual(entry['version'], manifest['version'])
        self.assertEqual(catalog['metadata']['version'], manifest['version'])
        self.assertEqual((ROOT / entry['source']).resolve(), PLUGIN.resolve())
        example = json.loads((ROOT / 'optional/repository-settings.example.json').read_text(encoding='utf-8'))
        self.assertEqual(example['enabledPlugins'], {'aeis@camvandy-tools': True})
        self.assertEqual(example['extraKnownMarketplaces']['camvandy-tools']['source']['repo'], 'camvandy/aeis')
