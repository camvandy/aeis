#!/usr/bin/env python3
"""Build deterministic release archives from canonical agent profiles."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import zipfile

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / 'plugins/aeis'
AGENTS = PLUGIN / 'com.github.copilot/agents'
ROLES = ('orchestrator', 'solver', 'critic', 'builder')


def version():
    value = json.loads((PLUGIN / 'plugin.json').read_text(encoding='utf-8'))['version']
    if not re.fullmatch(r'\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?', value):
        raise ValueError('Invalid version')
    return value


def archive(path, entries):
    with zipfile.ZipFile(path, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for name, data in sorted(entries.items()):
            info = zipfile.ZipInfo(name, (2020, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            z.writestr(info, data, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
    with zipfile.ZipFile(path) as z:
        if z.testzip() is not None:
            raise ValueError(f'Corrupt archive: {path}')


def build(output, tag=None):
    v = version()
    catalog = json.loads((ROOT / '.github/plugin/marketplace.json').read_text(encoding='utf-8'))
    if catalog['metadata']['version'] != v or catalog['plugins'][0]['version'] != v:
        raise ValueError('Manifest and catalog versions disagree')
    if tag is not None and tag != 'v' + v:
        raise ValueError('Tag does not match manifest version')
    if not re.search(rf'^## {re.escape(v)}(?:\s|$)', (ROOT / 'CHANGELOG.md').read_text(encoding='utf-8'), re.M):
        raise ValueError('Missing changelog entry')
    expected = {f'aeis-{role}.agent.md' for role in ROLES}
    if {p.name for p in AGENTS.iterdir()} != expected:
        raise ValueError('Expected exactly four canonical profiles')
    agents = {f'agents/{name}': (AGENTS / name).read_bytes() for name in expected}
    agents['LICENSE'] = (ROOT / 'LICENSE').read_bytes()
    standalone = dict(agents)
    standalone['VERSION'] = (v + '\n').encode()
    standalone['START-HERE.md'] = (f'# AEIS v{v}\n\nCopy the four files in `agents/` into your Copilot user agent directory (`~/.copilot/agents/`) or `.github/agents/` in one repository. Alternatively run `python scripts/aeis.py install` (global) or `python scripts/aeis.py init --repo PATH`. See [installation](docs/INSTALL.md), [architecture](docs/ARCHITECTURE.md), [acceptance](docs/ACCEPTANCE.md) and [connections](docs/CONNECTIONS.md). Select AEIS Orchestrator and Opus 5.5 if enabled. Do not enable both plugin and loose profiles. Live client tests remain required.\n').encode()
    for name in ('CHANGELOG.md', 'scripts/aeis.py', 'docs/INSTALL.md', 'docs/ARCHITECTURE.md', 'docs/ACCEPTANCE.md', 'docs/CONNECTIONS.md', 'optional/copilot-instructions.example.md', 'optional/repository-settings.example.json'):
        standalone[name] = (ROOT / name).read_bytes()
    output.mkdir(parents=True, exist_ok=True)
    paths = [output / f'AEIS-Agents-v{v}.zip', output / f'AEIS-Copilot-v{v}.zip']
    archive(paths[0], agents)
    archive(paths[1], standalone)
    sums = ''.join(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n' for p in paths)
    (output / 'SHA256SUMS.txt').write_text(sums, encoding='utf-8', newline='\n')
    return paths


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=ROOT / 'dist')
    parser.add_argument('--tag')
    args = parser.parse_args()
    for path in build(args.output, args.tag):
        print(path)
