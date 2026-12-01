#!/usr/bin/env python3
"""Render the reusable rubric into the static page and Markdown download."""
import argparse
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / 'docs'
START, END = '<!-- DESIGN RUBRIC START -->', '<!-- DESIGN RUBRIC END -->'


def items(values, ordered=False):
    tag = 'ol' if ordered else 'ul'
    return f'<{tag}>' + ''.join(f'<li>{escape(v)}</li>' for v in values) + f'</{tag}>'


def render(d):
    e = escape
    briefs = {
        'power': 'BLEED and fuel are easier to draft. Low-investment late POWER still lacks a proven job.',
        'midgame': 'Puncture reduces refill dependency; Reserve supplies more fuel at the same refill pace. Weak drafts and bosses remain the test.',
        'late': 'The MP multiplier is removed, but its fast, mobile finisher loop remains.',
        'breadth': 'More resource and setup options. Bat Master and the leading ending still have a strong pull.',
        'connections': 'Kills and regular refills feed a larger BLOOD pool. POWER can set up SPECIAL, and SPECIAL can feed DASH.',
        'theme': 'Rewards use Carmilla’s existing BLEED, health, BLOOD and transformation identity.',
        'limits': 'Costs remain, but dense packs could overfund the strongest route while bosses still starve POWER.',
        'restraint': 'Targeted changes address specific bottlenecks. Test this batch before adding more mechanics.',
    }
    rows = []
    for group in ('Core outcomes', 'Supporting qualities'):
        rows.append(f'<tbody role="rowgroup"><tr class="rubric-group" role="row"><th colspan="3">{group}</th></tr>')
        for c in d['criteria']:
            if c['group'] != group:
                continue
            rows.append(f'''<tr role="row">
<th scope="row" role="rowheader">{e(c['name'])}</th>
<td class="grade" role="cell">{e(c['grade'])}</td>
<td role="cell"><p>{e(briefs[c['id']])}</p><details><summary>Standard &amp; next evidence<span class="small"> · {e(c['confidence'])}</span></summary><p><strong>An A:</strong> {e(c['aStandard'])}</p><p><strong>Test:</strong> {e(c['test'])}</p></details></td>
</tr>''')
        rows.append('</tbody>')
    scale = ''.join(f'<dt>{e(s["grade"])} · {e(s["meaning"])}</dt><dd>{e(s["rule"])}</dd>' for s in d['scale'])
    return f'''{START}
<section class="rubric" aria-labelledby="assessment-title">
<h2 id="assessment-title">Overall {e(d['verdict']['grade'])} · promising, with one core gap</h2>
<p class="rubric-intro">Midgame support and kit connections improve on paper. Low-investment late POWER is still the least-resolved goal. These are <strong>projections for the packaged 0.4.12 candidate</strong>, not validated outcomes; the new repairs need live tests and unfinished Boiling BLEED earns no credit.</p>
<table class="reading-table rubric-table" role="table"><caption>Rubric v{e(d['rubricVersion'])} · projected grades, separate from confidence</caption><thead role="rowgroup"><tr role="row"><th scope="col" role="columnheader">Design goal</th><th scope="col" role="columnheader">Grade</th><th scope="col" role="columnheader">Assessment</th></tr></thead>{''.join(rows)}</table>
<div class="rubric-downloads"><a href="design-rubric.md" download>Full assessment &amp; reusable rubric</a><a href="rubric-scorecard.md" download>Blank playtest scorecard</a></div>
<details class="rubric-rules"><summary>Grading rules &amp; when to call it done</summary><dl>{scale}</dl>{items(d['rules'], True)}</details>
</section>
{END}'''


def recommendation(d):
    r = d['recommendation']
    return ('<!-- DESIGN RECOMMENDATION START -->\n'
            '<section class="next-decisions" aria-labelledby="recommendation-title">\n'
            f'<h2 id="recommendation-title">{escape(r["title"])}</h2>\n'
            f'<p><strong>{escape(r["lead"])}</strong></p>\n'
            + ''.join(f'<p>{escape(p)}</p>\n' for p in r['paragraphs'])
            + '</section>\n<!-- DESIGN RECOMMENDATION END -->')


def markdown(d):
    out = [f'# Carmilla design rubric v{d["rubricVersion"]}', '', d['scenario']['name'], '',
           d['scenario']['status'], '', f'**Overall: {d["verdict"]["grade"]}.** {d["verdict"]["headline"]}', '',
           d['verdict']['summary'], '', d['verdict']['stop'], '', '## Assessment scope', '']
    out += ['- ' + value for value in d['scenario']['assumptions']]
    out += ['', '## Reusable grading scale', '']
    out += [f'- **{s["grade"]}: {s["meaning"]}.** {s["rule"]}' for s in d['scale']]
    out += ['', d['verdict']['basis'], '', '## Grading rules', '']
    out += [f'{i}. {r}' for i, r in enumerate(d['rules'], 1)]
    out += ['', '## Current grades', '', '| Criterion | Grade | Group |', '| --- | --- | --- |']
    out += [f'| {c["name"]} | {c["grade"]} | {c["group"]} |' for c in d['criteria']]
    for c in d['criteria']:
        out += ['', f'### {c["name"]} — {c["grade"]}', '', f'**An A:** {c["aStandard"]}', '',
                c['assessment'], '', f'**Remaining gap:** {c["gap"]}', '',
                f'**Next evidence:** {c["test"]}', '', c['progress'], '', c['confidence']]
    out += ['', '## Blood Reserve’s contribution', '', ' → '.join(d['reserve']['loop']), '']
    for key in ('assessment', 'condition', 'example', 'risk', 'without'):
        out += [d['reserve'][key], '']
    out += ['## Expected run curve', '']
    out += [f'- **{s["stage"]}:** {s["expected"]} {s["watch"]}' for s in d['stages']]
    out += ['', '## What to evaluate next', '']
    out += [f'{i}. {s}' for i, s in enumerate(d['nextEvidence'], 1)]
    out += ['', '## Source context', '']
    out += [f'- [{s["label"]}]({s["href"]})' for s in d['sources']]
    r = d['recommendation']
    out += ['', '## ' + r['title'], '', '**' + r['lead'] + '**', '']
    for paragraph in r['paragraphs']:
        out += [paragraph, '']
    return '\n'.join(out).rstrip() + '\n'


def scorecard(d):
    out = [f'# Carmilla scorecard — rubric v{d["rubricVersion"]}', '',
           'Use the [fixed rubric standards](design-rubric.md). Save a new copy per iteration.', '',
           '- Package / commit:', '- Date:', '- Implemented changes:', '- Assumptions / excluded changes:',
           '- Starter, ultimate, talents and rarities:', '- Level, day/night, difficulty and solo/team context:',
           '- Items/stats and encounters compared:', '- Evidence links / observations:', '',
           '| Criterion | Grade | Confidence / evidence | Remaining gap / next test |',
           '| --- | --- | --- | --- |']
    out += [f'| {c["name"]} | | | |' for c in d['criteria']]
    out += ['', '- Overall judgment:', '- Which core goals are still below B?',
            '- Is the weakest relevant POWER phase covered?',
            '- Did the weaker route improve, or did every route get stronger?',
            '- Are costs and night healing still meaningful?',
            '- Stop, playtest further, or make one targeted change? Why?', '']
    return '\n'.join(out)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    d = json.loads((SITE / 'design-rubric.json').read_text())
    index = SITE / 'index.html'
    old = index.read_text()
    assert START in old and END in old, 'Missing rubric insertion markers'
    a, b = old.index(START), old.index(END) + len(END)
    updated = old[:a] + render(d) + old[b:]
    rec_start, rec_end = '<!-- DESIGN RECOMMENDATION START -->', '<!-- DESIGN RECOMMENDATION END -->'
    a, b = updated.index(rec_start), updated.index(rec_end) + len(rec_end)
    updated = updated[:a] + recommendation(d) + updated[b:]
    outputs = {index: updated, SITE / 'design-rubric.md': markdown(d),
               SITE / 'rubric-scorecard.md': scorecard(d)}
    for path, text in outputs.items():
        if args.check:
            if not path.exists() or path.read_text() != text:
                raise SystemExit(f'Rubric export is stale: {path.relative_to(ROOT)}')
        else:
            path.write_text(text)
    print('Rubric exports match.' if args.check else 'Updated rubric page and downloads.')


if __name__ == '__main__':
    main()
