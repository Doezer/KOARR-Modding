#!/usr/bin/env python3
"""Check that each mod's packaged version agrees with its ZIP, checksum, READMEs and metadata.

The version declared by each packaging script (or VERSION file) is the source of truth.
Run from anywhere: python common/tools/check_versions.py
"""
import hashlib
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
errors = []


def check(condition, message):
    if not condition:
        errors.append(message)


def script_version(path):
    match = re.search(r"^VERSION = '([^']+)'", (ROOT / path).read_text(encoding='utf-8'), re.M)
    if not match:
        raise SystemExit(f'{path}: no VERSION constant')
    return match.group(1)


def check_release(folder, archive):
    """The published ZIP and its checksum exist, and the checksum matches the ZIP."""
    zip_path = ROOT / folder / 'dist' / archive
    sha_path = zip_path.with_suffix('.zip.sha256')
    check(zip_path.is_file(), f'{folder}/dist/{archive} is missing')
    check(sha_path.is_file(), f'{folder}/dist/{sha_path.name} is missing')
    if zip_path.is_file() and sha_path.is_file():
        digest = hashlib.sha256(zip_path.read_bytes()).hexdigest()
        check(sha_path.read_text() == f'{digest}  {archive}\n',
              f'{folder}/dist/{sha_path.name} does not match {archive}')


def check_readmes(folder, archive, title_version):
    title = (ROOT / folder / 'README.md').read_text(encoding='utf-8').splitlines()
    title = next((line for line in title if line.startswith('# ')), '')
    if title_version:
        check(title_version in title, f'{folder}/README.md title does not name {title_version}: {title!r}')
    root = (ROOT / 'README.md').read_text(encoding='utf-8')
    check(f'{folder}/dist/{archive}' in root, f'README.md does not link {folder}/dist/{archive}')


# All Quest Markers: VERSION file, CHANGELOG entry.
version = (ROOT / 'all-quest-markers/VERSION').read_text().strip()
archive = f'AllQuestMarkers-{version}.zip'
check_release('all-quest-markers', archive)
check_readmes('all-quest-markers', archive, None)
check(re.search(rf'^## {re.escape(version)}$', (ROOT / 'all-quest-markers/CHANGELOG.md').read_text(), re.M),
      f'all-quest-markers/CHANGELOG.md has no "## {version}" entry')

# Quest Hider: packaging script, README title, Nexus metadata.
version = script_version('quest-hider/tools/package_quest_hider.py')
archive = f'QuestHider-{version}.zip'
check_release('quest-hider', archive)
check_readmes('quest-hider', archive, version)
meta = json.loads((ROOT / 'quest-hider/docs/quest-hider-nexus-metadata.json').read_text(encoding='utf-8'))
check(meta.get('version') == version, f'Quest Hider Nexus metadata version {meta.get("version")} != {version}')
main = meta.get('main_file', {})
check(main.get('version') == version, f'Quest Hider Nexus main_file version {main.get("version")} != {version}')
check(main.get('source') == f'dist/{archive}', f'Quest Hider Nexus main_file source {main.get("source")} != dist/{archive}')

# Inventory Plus: packaging script ("0.7.4-preview" is titled "0.7.4 preview").
version = script_version('inventory-plus/tools/package_inventory_plus.py')
archive = f'InventoryPlus-{version}.zip'
check_release('inventory-plus', archive)
check_readmes('inventory-plus', archive, version.replace('-', ' '))

# Inventory Plus stats probe: diagnostic, published ZIP only.
version = script_version('inventory-plus/tools/package_stats_probe.py')
check_release('inventory-plus', f'InventoryPlus-StatsProbe-{version}.zip')

if errors:
    print('Version inconsistencies:', *errors, sep='\n- ')
    sys.exit(1)
print('Versions consistent.')
