#!/usr/bin/env python3
"""Optional offline installer for the four AEIS profiles. No runtime service."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
NAMES = tuple(f'aeis-{role}.agent.md' for role in ('orchestrator', 'solver', 'critic', 'builder'))


def digest(data):
    return hashlib.sha256(data).hexdigest()


def regular(path):
    if path.is_symlink() or (path.exists() and not path.is_file()):
        raise ValueError(f'Not a regular file: {path}')
    return path.exists()


def atomic_write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix='.aeis-', dir=path.parent)
    try:
        with os.fdopen(fd, 'wb') as stream:
            stream.write(data)
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)


def distribution():
    plugin = ROOT / 'plugins/aeis'
    if (plugin / 'plugin.json').is_file():
        version = json.loads((plugin / 'plugin.json').read_text(encoding='utf-8'))['version']
        source = plugin / 'com.github.copilot/agents'
    else:
        version = (ROOT / 'VERSION').read_text(encoding='utf-8').strip()
        source = ROOT / 'agents'
    if not re.fullmatch(r'\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?', version):
        raise ValueError('Invalid distribution version')
    return version, {name: (source / name).read_bytes() for name in NAMES}


def repo_root(path):
    requested = path.expanduser().resolve(strict=True)
    result = subprocess.run(['git', '-C', str(requested), 'rev-parse', '--show-toplevel'],
                            capture_output=True, text=True, check=True)
    if Path(result.stdout.strip()).resolve() != requested:
        raise ValueError('--repo must name the Git working-tree root')
    return requested


def ensure_no_symlinks(path, stop):
    # Refuse symlinked installation directories under the selected resolved root.
    for p in (path, *path.parents):
        if p == stop:
            break
        if p.is_symlink():
            raise ValueError(f'Symlinked installation path: {p}')
        if p.exists() and not p.is_dir():
            raise ValueError(f'Not a directory: {p}')


def load_receipt(path, target):
    if not regular(path):
        return None
    obj = json.loads(path.read_text(encoding='utf-8'))
    if (obj.get('target') != str(target) or set(obj.get('hashes', {})) != set(NAMES)
            or any(not isinstance(v, str) or not re.fullmatch(r'[0-9a-f]{64}', v)
                   for v in obj['hashes'].values())):
        raise ValueError('Invalid installation receipt; inspect manually')
    return obj


def run(args):
    version, files = distribution()
    if args.command == 'version':
        print(version)
        return 0
    if args.command == 'init' and args.repo is None:
        raise ValueError('init requires --repo PATH')
    home = args.home.expanduser().resolve()
    root = repo_root(args.repo) if args.repo is not None else home
    target = root / ('.github/agents' if args.repo is not None else 'agents')
    ensure_no_symlinks(target, root)
    receipt_dir = home / 'aeis-installations'
    ensure_no_symlinks(receipt_dir, home)
    receipt = receipt_dir / (digest(str(target).encode('utf-8')) + '.json')
    old = load_receipt(receipt, target)
    wanted = {n: digest(b) for n, b in files.items()}
    current = {n: digest((target / n).read_bytes()) if regular(target / n) else None for n in NAMES}
    if args.command == 'doctor':
        print(f'Package {version}; target {target}; installed receipt {old.get("version") if old else "none"}')
        for n in NAMES:
            status = ('missing' if current[n] is None else 'managed' if old and current[n] == old['hashes'][n]
                      else 'identical-unmanaged' if current[n] == wanted[n] else 'conflicting')
            print(f'{status}: {n}')
        return 0 if old and all(current[n] == old['hashes'][n] for n in NAMES) else 1
    if args.command in ('install', 'init'):
        if old and current == old['hashes'] == wanted:
            print('Already installed; no changes.')
            return 0
        if old or any(v is not None for v in current.values()):
            raise ValueError('Existing AEIS files or receipt; use update for managed copies, otherwise back up and resolve manually')
    elif args.command in ('update', 'uninstall'):
        if not old or current != old['hashes']:
            raise ValueError('Missing or modified managed files; refusing to overwrite or remove them')
        if args.command == 'update' and current == wanted and old.get('version') == version:
            print('Already current; no changes.')
            return 0
    print(f'{"DRY RUN: " if args.dry_run else ""}{args.command} {version} -> {target}')
    if args.dry_run:
        return 0
    # Recheck all state before mutation. Not a cross-process lock; close active editors.
    for n in NAMES:
        path = target / n
        observed = digest(path.read_bytes()) if regular(path) else None
        if observed != current[n]:
            raise ValueError(f'Concurrent change to {path}; aborting')
    if args.command == 'uninstall':
        for n in NAMES:
            (target / n).unlink()
        receipt.unlink()
    else:
        for n, data in files.items():
            atomic_write(target / n, data)
        atomic_write(receipt, (json.dumps({'version': version, 'target': str(target), 'hashes': wanted}, indent=2) + '\n').encode('utf-8'))
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=('install', 'init', 'update', 'doctor', 'version', 'uninstall'))
    parser.add_argument('--repo', type=Path, help='Existing Git repository root')
    parser.add_argument('--home', type=Path, default=Path.home() / '.copilot', help='Copilot home (including receipts)')
    parser.add_argument('--dry-run', action='store_true')
    try:
        return run(parser.parse_args())
    except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as exc:
        print(f'AEIS: {exc}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
