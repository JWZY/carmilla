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
    v = d['verdict']
    rows = []
    for group in ('Core outcomes', 'Supporting qualities'):
        rows.append(f'<tbody><tr class="rubric-group" role="row"><th colspan="4">{group}</th></tr>')
        for c in d['criteria']:
            if c['group'] != group:
                continue
            rows.append(f'''<tr role="row">
<th scope="row" role="rowheader">{e(c['name'])}</th>
<td class="rubric-grade" role="cell"><span class="rubric-mobile-label">Grade</span>{e(c['grade'])}</td>
<td role="cell"><span class="rubric-mobile-label">Current assessment</span><p>{e(c['assessment'])}</p><p class="rubric-gap">{e(c['gap'])}</p><details><summary>What would move this grade?</summary><p>{e(c['progress'])}</p><p>{e(c['test'])}</p><p class="small">{e(c['confidence'])}</p></details></td>
<td role="cell"><span class="rubric-mobile-label">An A looks like</span>{e(c['aStandard'])}</td>
</tr>''')
        rows.append('</tbody>')
    scale = ''.join(f'<div><dt>{e(s["grade"])} · {e(s["meaning"])}</dt><dd>{e(s["rule"])}</dd></div>' for s in d['scale'])
    reserve = d['reserve']
    stages = ''.join(f'<tr><th scope="row">{e(s["stage"])}</th><td>{e(s["expected"])}</td><td>{e(s["watch"])}</td></tr>' for s in d['stages'])
    sources = ' · '.join(f'<a href="{e(s["href"])}">{e(s["label"])}</a>' for s in d['sources'])
    return f'''{START}
<section id="design-rubric" class="page" aria-labelledby="rubric-title" hidden>
<header><p class="eyebrow">Design rubric v{e(d['rubricVersion'])} / {e(d['asOf'])}</p><h1 id="rubric-title">How close is the rework?</h1><p class="lede">{e(d['scenario']['name'])}. Grade the goals, then judge whether the remaining gaps matter enough to keep changing the kit.</p></header>
<p class="context-boundary"><strong>{e(d['scenario']['status'])}.</strong> Grades assess the prepared candidate; they are projections, not playtest results or talent tiers.</p>
<div class="rubric-verdict"><h2>Overall {e(v['grade'])} · {e(v['headline'])}</h2><p>{e(v['summary'])}</p><p>{e(v['stop'])}</p></div>
<details class="context-disclosure"><summary>What this assessment includes</summary>{items(d['scenario']['assumptions'])}</details>
<div class="rubric-links"><a href="design-rubric.md" download>Download the rubric & assessment</a><a href="rubric-scorecard.md" download>Blank scorecard for the next iteration</a><a href="design-rubric.json" download>Structured rubric data</a></div>
<table class="rubric-table" role="table"><caption>Nine criteria · four core outcomes · projected grades, separate from confidence</caption><thead role="rowgroup"><tr role="row"><th scope="col" role="columnheader">Design goal</th><th scope="col" role="columnheader">Grade</th><th scope="col" role="columnheader">Current assessment</th><th scope="col" role="columnheader">What an A looks like</th></tr></thead>{''.join(rows)}</table>
<section class="rubric-section" aria-labelledby="rubric-scale-title"><h2 id="rubric-scale-title">Use the same standard next time.</h2><dl class="rubric-scale">{scale}</dl><p class="small">{e(v['basis'])}</p><details class="context-disclosure"><summary>Grading rules and the stopping standard</summary>{items(d['rules'], True)}</details></section>
<section class="rubric-section" aria-labelledby="rubric-reserve-title"><p class="eyebrow">Blood Reserve / its place in the package</p><h2 id="rubric-reserve-title">Generation becomes access.</h2><ol class="rubric-loop">{''.join(f'<li>{e(step)}</li>' for step in reserve['loop'])}</ol><p>{e(reserve['assessment'])}</p><p>{e(reserve['condition'])}</p><p class="map-note">{e(reserve['example'])}</p><p>{e(reserve['risk'])}</p><p>{e(reserve['without'])}</p></section>
<section class="rubric-section" aria-labelledby="rubric-stages-title"><h2 id="rubric-stages-title">The expected run curve.</h2><div class="rubric-stage-scroll" role="region" aria-label="Expected run curve comparison" tabindex="0"><table class="rubric-stages"><thead><tr><th scope="col">Stage</th><th scope="col">Expected change</th><th scope="col">Remaining concern</th></tr></thead><tbody>{stages}</tbody></table></div></section>
<section class="rubric-section" aria-labelledby="rubric-next-title"><h2 id="rubric-next-title">What would settle the stopping decision?</h2>{items(d['nextEvidence'], True)}<p><strong>The next question is whether lightly invested POWER earns its cast time late game.</strong> That is more informative than adding another mechanic to every red talent.</p></section>
<p class="source-line">Based on the author’s supplied goals and build observations, recorded package behavior, and explicitly stated assumptions. Grades are design analysis.<br>{sources}</p>
</section>
{END}'''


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
    return '\n'.join(out) + '\n'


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
    if START in old:
        a, b = old.index(START), old.index(END) + len(END)
        if old[b:b + 1] == '\n':
            b += 1
        old = old[:a] + old[b:]
    assert '<footer>' in old
    updated = old.replace('<footer>', render(d) + '\n<footer>', 1)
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
