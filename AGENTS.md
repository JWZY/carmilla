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
- In the published 0.4.11 baseline, Blood Reserve is vanilla +20/25/30/35% maximum BLOOD. No movement-speed or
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
- The tier UI is retired. Do not clear browser storage key carmilla-tier-list-v1.
  Preserve historical dataset grouping overrides:
  Heartbreak / Mistress of Pain / Mass Punishment ULT-only, Cruel Strike DSH-only,
  Injection SPL-only. Keep rework-focus red names.
- The Working read, Sources/session notes and Onslaught color-study pages were
  removed. Do not restore them without a new request. Repository context is not
  a reason to recreate those site pages.
- Prefer relative site asset/fetch URLs so /carmilla/ works. Keep fonts and icons
  local and preserve their provenance/credits. Run scripts/check_site.py plus
  browser checks on desktop and mobile for page or deployment changes.
- No new gameplay rework has been approved by the site-publication request.

## Latest direction — 30 November 2026

- Start with context/current-0.4.12.md and docs/releases/0.4.12-candidate.md.
- Blood Reserve: native capacity restored, +20/30/40/50% maximum BLOOD and matching
  generation. Fractions carry between gains and reset at cap/consume-all/ownership.
  The full-BLOOD TRAIT reset and BR-READY-01 are superseded; do not implement them.
- Cruel Strike and Mass Punishment descriptions are vanilla. MP still excludes
  Cruel's bonus and retains its shortcut. Onslaught arms six seconds; normal
  claw finisher is 30 damage / 5 BLOOD / 10 stagger. Version remains 0.4.12.
- Puncture's earlier zero-BLOOD failure has an integer-selector/event-routing repair
  needing a live retest. Life Tap now has a POWER-specific interruption guard
  based on Kintaro; it needs live validation. Other actions remain open.
- Boiling: refresh regen and apply 20% total direct-hit BLEED over five seconds
  while ANY active REGENERATION is present and the talent is owned. Approved,
  regeneration replenishment after expiry and paid-Life-Tap trigger are implemented,
  untested. The 20% BLEED effect is unfinished: native status is mapped, but
  self/status/prop exclusions and complete hit coverage still need verification.
- The new native-hooks candidate is local only. The public prerelease is the earlier
  finisher build. Do not confuse package checks with playtests or either archive.
- Keep source quotes and historical package hashes; later decisions win.

## Reusable rubric — resource revision

- docs/design-rubric.json is the source; scripts/export_rubric.py renders the page
  and Markdown. Rubric v1.1 has eight criteria: the author removed usability. Keep the remaining
  criteria, grade anchors and standards fixed; do not restore that row.
- The current projection is overall B; the previous MP + hypothetical Reserve
  assessment is saved in docs/design-rubric-before-resource-rework.json and .md.
- Grades express goal attainment, separate from evidence confidence, talent tiers
  and the author’s base-game 10 / 8 / 4 build ratings. Do not claim new playtests.

## Site scope — consolidated 30 November 2026

- Exactly two pages: Current rework (#review) and Design review (#design-rubric).
  Read context/site-consolidation.md before adding sections or restoring old UI.
- Talent comparison, tiers, base kits and detailed inventory are retired. Original
  datasets, quotes and images remain reference files, not active site pages.
- Keep current mechanics in one table. Build paths, connections, goals and actionable
  community insights belong in the concise design review. Do not duplicate them.
- scripts/export_rubric.py replaces only its marked block inside Design review;
  preserve the fixed rubric source and full Markdown/scorecard downloads.
- No active JavaScript reads or writes localStorage. Old tier placements remain
  available to their owner even though the board is gone.
