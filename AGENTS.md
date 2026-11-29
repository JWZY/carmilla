# Carmilla site and context

This repository owns the standalone workbench and knowledge handoff. It does not
contain the mod implementation. Start with context/README.md and
context/0.4.11-handoff.md before answering questions or making changes.

- Publish only docs/ through GitHub Pages (main, /docs). The inherited domain
  makes the project available at https://javanwang.com/carmilla/. Do not add a
  CNAME that would try to take over the personal homepage.
- Keep confirmed release behavior, author-assessed base-game strength, decoded
  data and proposals distinct. Historical documents never override current state.
- Keep version 0.4.11 as the recorded baseline; do not regenerate an old candidate
  from the historical 0.4.3 instructions. Link implementation work to the original
  RavenswatchModManager repository and the pinned revision script.
- Blood Reserve is vanilla +20/25/30/35% maximum BLOOD. No movement-speed or
  attack-speed bonus remains. Blood Rage’s revised BLEED reward and Seductive
  Provocation’s boss eligibility are player-confirmed. Crimson is approved and
  packaged; final in-game appearance is a separate check.
- Do not reopen retired compatibility concerns or version-matching work. Follow
  context/open-questions.md for the actual outstanding checks.
- Preserve all original quoted wording; annotate later decisions outside quotes.
  Do not identify the person in screenshots beyond attribution supplied by the user.
- User build ratings are DEFENSE + ULTIMATE 10, SPECIAL 8, POWER 4. They are
  qualitative base-game assessments and must not become measured DPS claims or
  automatic S/A/B/C/D talent ranks.
- Preserve browser storage key carmilla-tier-list-v1 and grouping overrides:
  Heartbreak / Mistress of Pain / Mass Punishment ULT-only, Cruel Strike DSH-only,
  Injection SPL-only. Keep rework-focus red names.
- The Working read, Sources/session notes and Onslaught color-study pages were
  removed. Do not restore them without a new request. Repository context is not
  a reason to recreate those site pages.
- Prefer relative site asset/fetch URLs so /carmilla/ works. Keep fonts and icons
  local and preserve their provenance/credits. Run scripts/check_site.py plus
  browser checks on desktop and mobile for page or deployment changes.
- No new gameplay rework has been approved by the site-publication request.

## Latest direction — 29 November 2026

- The author selected removing Cruel Strike's damage bonus from Mass Punishment
  while retaining the vanilla shortcut. This supersedes additive stacking.
- Read docs/releases/0.4.12-candidate.md for actual candidate scope and proof.
  Published gameplay remains 0.4.11; do not call the candidate game-tested.
- MP combo, attack budget, hit count, effects and native damage selector remain
  unchanged, as do ordinary Cruel Strike attacks and Seductive Provocation.
- Boiling Blood from paid Life Tap is prepared as an optional builder addition,
  outside the focused MP candidate. Blood Reserve's full-BLOOD normal-form reset
  still needs its capacity-retention rule and controller-specific reset wiring.
- Keep the author's 5.2 total MP example: 35 × 5.2 × 2.75 = 500.5 before,
  35 × 5.2 = 182 with the selected fix. The earlier 243.25 additive result is
  historical. These are illustrative isolated hits, not measured total DPS.
- Life Tap and Blood Rage are alternative starters. Do not add their proposed
  benefits together as a normal single-build synergy.

## Reusable rubric — 29 November 2026

- The Design rubric page evaluates hypothetical 0.4.12 + Blood Reserve, not the
  actual candidate ZIP. Capacity replacement is an assessment assumption only;
  Boiling Blood's Life Tap addition remains excluded.
- `docs/design-rubric.json` is the source for stable rubric v1 criteria and this
  assessment. `python3 scripts/export_rubric.py` renders the page and Markdown;
  use `--check` to verify they agree. Keep older assessment snapshots when regrading.
- Grades measure goal attainment, not talent tiers, player skill, tested build
  strength or a new numerical 10 / 8 / 4 baseline. Overall B is editorial.
