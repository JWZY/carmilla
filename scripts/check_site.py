#!/usr/bin/env python3
"""Validate this static Pages export without installing dependencies."""
import hashlib
import json
from html.parser import HTMLParser
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / 'docs'
errors = []


def require(condition, message):
    if not condition:
        errors.append(message)


def reference(source, raw, site_asset=False):
    if not raw or '${' in raw:
        return
    url = urlsplit(raw.strip('<>'))
    if url.scheme or url.netloc or not url.path:
        return
    require(not url.path.startswith('/'), f'Root-relative reference: {source.relative_to(ROOT)} → {raw}')
    target = (source.parent / unquote(url.path)).resolve()
    require(target.is_relative_to(ROOT), f'Escapes repo: {source.relative_to(ROOT)} → {raw}')
    require(target.exists(), f'Missing reference: {source.relative_to(ROOT)} → {raw}')
    if site_asset:
        require(target.is_relative_to(SITE), f'Asset outside Pages: {raw}')


class Page(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.source, self.routes = source, []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'section' and 'page' in attrs.get('class', '').split():
            self.routes.append(attrs['id'])
        for key in ('href', 'src'):
            if key in attrs:
                reference(self.source, attrs[key], site_asset=key == 'src' or tag == 'link')


page = Page(SITE / 'index.html')
page.feed(page.source.read_text())
expected_routes = {'review', 'design-rubric'}
require(set(page.routes) == expected_routes, 'Unexpected page routes')

json_files = list(ROOT.rglob('*.json'))
for path in json_files:
    try:
        json.loads(path.read_text())
    except (ValueError, UnicodeError) as exc:
        errors.append(f'Invalid JSON: {path.relative_to(ROOT)}: {exc}')

for path in SITE.glob('*.css'):
    for raw in re.findall(r'url\([\s\'"]*([^\)\'"\s]+)', path.read_text()):
        reference(path, raw, site_asset=True)
for path in SITE.glob('*.js'):
    for raw in re.findall(r'(?:fetch|readJson)\([\'\"]([^\'\"]+)', path.read_text()):
        reference(path, raw, site_asset=True)
    for raw in re.findall(r'(?:href|src)="([^"\n]+)"', path.read_text()):
        reference(path, raw, site_asset=True)
for path in ROOT.rglob('*.md'):
    # Markdown links; historical code paths in backticks are intentionally not executable links.
    for raw in re.findall(r'!?\[[^\]\n]*\]\(([^\)\n]+)\)', path.read_text()):
        reference(path, raw)

research = json.loads((SITE / 'research.json').read_text())
atlas = json.loads((SITE / 'talent-atlas.json').read_text())
groups = json.loads((SITE / 'talent-groups.json').read_text())
builds = json.loads((SITE / 'build-baseline.json').read_text())
context = json.loads((SITE / 'rework-context.json').read_text())
rubric = json.loads((SITE / 'design-rubric.json').read_text())
require(rubric['rubricVersion'] == '1.1', 'Expected rubric v1.1')
require(len(rubric['criteria']) == 8, 'Rubric v1.1 must contain eight criteria')
require(len({c['id'] for c in rubric['criteria']}) == 8, 'Duplicate rubric criterion IDs')
require(sum(c['group'] == 'Core outcomes' for c in rubric['criteria']) == 4, 'Expected four core rubric outcomes')
require([s['grade'] for s in rubric['scale']] == ['A', 'B', 'C', 'D', 'F'], 'Rubric grade anchors changed')
require('gameplay untested' in rubric['scenario']['status'], 'Candidate must not claim a live test')
prior = json.loads((SITE / 'design-rubric-before-resource-rework.json').read_text())
require(rubric['scale'] == prior['scale'] and rubric['rules'] == [r.replace('rubric v1 criteria', 'rubric v1.1 criteria') for r in prior['rules']], 'Retained rubric standards changed')
require([(c['id'], c['name'], c['group'], c['aStandard']) for c in rubric['criteria']] ==
        [(c['id'], c['name'], c['group'], c['aStandard']) for c in prior['criteria'] if c['id'] != 'usability'], 'Only the author-requested usability criterion may be removed')
candidate = json.loads((SITE / 'releases/0.4.12-candidate-checks.json').read_text())
require(context['candidate']['zipSha256'] == candidate['zipSha256'], 'Candidate checksum mismatch')
require(not candidate['checks']['live_playtest'], 'Candidate live-test status changed')
require(len(research['talents']) == 26, 'Carmilla inventory must have 26 talents')
require(len(atlas['records']) == 52, 'Comparison must have 52 Scarlet/Aladdin talents')
require(sum(len(v) for v in groups['groups'].values()) == 78, 'Grouping coverage must contain 78 talents')
for hero, records in groups['groups'].items():
    names = {t['name'] for t in research['talents']} if hero == 'Carmilla' else {t['name'] for t in atlas['records'] if t['hero'] == hero}
    require(set(records) == names, f'Grouping mismatch for {hero}')
for talent, expected in {'Heartbreak':['ULTIMATE 1'], 'Mistress of Pain':['ULTIMATE 2'], 'Mass Punishment':['ULTIMATE 2'], 'Cruel Strike':['DASH'], 'Injection':['SPECIAL']}.items():
    require(groups['groups']['Carmilla'][talent] == expected, f'Grouping override changed: {talent}')
require(len(builds['catalog']) == 19, 'Build catalog must contain 19 icons')
require([b['rating'] for b in builds['builds']] == [10, 8, 4], 'Author build ratings changed')
for name, icon in builds['catalog'].items():
    reference(SITE / 'build-baseline.json', icon['icon'], site_asset=True)
for build in builds['builds']:
    require(len(build['pictured']) == 10, f'Expected ten slots: {build["id"]}')
    require(set(build['pictured']) <= builds['catalog'].keys(), f'Unknown pictured talent: {build["id"]}')
    for key in ('sourceImage', 'talentStrip'):
        reference(SITE / 'build-baseline.json', build[key], site_asset=True)
    require(hashlib.sha256((SITE / build['sourceImage']).read_bytes()).hexdigest() == build['sourceSha256'], f'Source image hash differs: {build["id"]}')
require(len(context['release']['changes']) == 8, 'Expected eight release entries')
require(len(context['goals']) == 4, 'Expected four design goals')
require(sum(len(t['ideas']) for t in context['themes']) == 16, 'Expected sixteen discussion ideas')
require(context['release']['version'] == '0.4.11', 'Current release version changed')
checks = json.loads((SITE / 'releases/0.4.11-checks.json').read_text())
require(context['release']['zipSha256'] == checks['zipSha256'], 'Release checksum mismatch')
# Retiring the tier UI must not erase the user's saved browser rankings.
require(not re.search(r'localStorage\.(?:clear|removeItem|setItem)\(', (SITE / 'app.js').read_text()), 'Active site must not mutate stored rankings')
require(len(re.findall(r'data-page=', page.source.read_text())) == 2, 'Expected exactly two navigation links')
require(set(re.findall(r'<script[^>]+src="([^?"]+)', page.source.read_text())) == {'app.js'}, 'Retired page scripts must not load')
require((SITE / '.nojekyll').exists(), 'Missing .nojekyll')
require(not (SITE / 'CNAME').exists(), 'Project must inherit the domain; do not set CNAME')
for path in ROOT.rglob('*'):
    if path.is_file() and '.git' not in path.parts:
        require(path.suffix.lower() not in {'.zip', '.exe', '.dll', '.lua', '.gen'}, f'Unexpected implementation/binary file: {path.relative_to(ROOT)}')
for item in json.loads((ROOT / 'context/images/provenance.json').read_text()):
    require(hashlib.sha256((ROOT / item['repositoryPath']).read_bytes()).hexdigest() == item['sha256'], f'Original attachment hash mismatch: {item["id"]}')

if errors:
    print('\n'.join(errors), file=sys.stderr)
    raise SystemExit(1)
print(f'PASS: {len(page.routes)} routes, 78 archived comparison talents, 26 archived Carmilla talents, 30 build slots / 19 icons, four original attachments, {len(json_files)} JSON files and local references.')
