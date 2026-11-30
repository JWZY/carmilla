# Carmilla rework notebook

Two pages for the current working session:

- **Current rework** (`#review`): the combined 0.4.12 behavior table, evidence status,
  unfinished Reserve guard and package details. Published gameplay remains 0.4.11.
- **Design review** (`#design-rubric`): the three base-game build paths, concise
  eight-criterion rubric and next playtest decisions.

The talent comparison, tier board, base kits, detailed inventory, standalone build,
direction, connections and discussion pages were retired on 30 November 2026.
Their source data, original quotes, screenshots and history remain in this repo;
see the [consolidation record](https://github.com/JWZY/carmilla/blob/main/context/site-consolidation.md).
Old hashes redirect to the appropriate surviving page. Saved tier rankings under
`carmilla-tier-list-v1` are untouched; no active code accesses browser storage.

## Working files

- `index.html`: both pages; complete readable content before JavaScript runs.
- `app.js`: two-page navigation, legacy hash redirects and keyboard focus.
- `style.css`: responsive reading tables, local fonts and existing paper/crimson style.
- `rework-context.json`: full release/candidate and historical discussion record.
- `design-rubric.json`: fixed rubric standards and full assessment.
- `../scripts/export_rubric.py`: renders the concise rubric block in place and
  exports `design-rubric.md` plus `rubric-scorecard.md`. Keep the surrounding
  design-page content outside the generated markers.
- `build-baseline.json` / `build-baseline.md`: original picks, ratings and screenshots.
- `research.json`, `talent-atlas.json`, `talent-groups.json`, `base-kits.json`:
  retained historical datasets, not current routes.

## Preview and validate

From the repository root:

```sh
python3 scripts/export_rubric.py
python3 scripts/export_rubric.py --check
python3 scripts/check_site.py
node --check docs/app.js
python3 -m http.server 8765 --bind 127.0.0.1 --directory docs
```

Visit [the local preview](http://127.0.0.1:8765/) or
[the published site](https://javanwang.com/carmilla/).

All runtime assets are local. The site does not modify game files. Historical
research never overrides the current candidate or author-confirmed behavior.
