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

## Approved but unfinished — 30 November 2026

- Start with context/trait-readiness-handoff.md (BR-READY-01). Preserve Reserve’s
  proc while transformation TRAIT is already ready. The author deferred completion
  to an agent with game-file access; this is selected work, not an open proposal.
- Gate both the reset and Reserve cooldown entry using verified native readiness
  data. No getter is mapped here. Do not guess one or use R.ability.ready().
- The handoff changes no gameplay or ZIP. Keep the existing limitation visible
  until implemented; do not raise rubric grades or claim live confirmation.

## Packaged direction — revised 30 November 2026

- Read docs/releases/0.4.12-candidate.md for the current package, source and live checks.
  Default 0.4.12 includes Puncture 7/10/13/16 BLOOD per kill (replacing explosions),
  Blood Reserve full-BLOOD normal-form TRAIT reset every 20/17/14/11 seconds
  (replacing capacity), and the MP-only Cruel damage exception with shortcut intact.
- Normal claw finisher has +25% damage/BLOOD/stagger: 30 / 5 / 10 at level 1,
  full chain 54 / 13 / 18. First four hits and ultimate base values stay unchanged.
  The finisher bonus ratio is +400% (5×), formerly +300% (4×). Live tests pending.
- Onslaught now arms for 6 seconds, increased from 3. Damage, stagger, next-DASH
  consumption and SPECIAL rearming are unchanged. New timing is untested in game.
  Published 0.4.11 still has 3 seconds; preserve those historical references.
- Source is 96ed7576 on codex/carmilla-0.4.12 in RavenswatchModManager. The ZIP is
  package-checked (45 focused cases), not live-tested. It is now published as a prerelease;
  0.4.11 remains the stable baseline; do not conflate the two.
- Reserve can consume its proc while TRAIT is already ready. Do not claim useful-
  reset-only gating. Update6 Life Tap has a separate unchanged ten-second timer.
- Boiling Blood from paid Life Tap remains an optional builder flag, excluded
  from the default ZIP. Seductive Provocation stays as shipped.
- MP’s own damage, effects, hit budget, combo and shortcut remain unchanged.
  Preserve the illustrative calculation: 35 × 5.2 × 2.75 = 500.5 before;
  35 × 5.2 = 182 after. Neither figure is measured total DPS.
- Blood Rage’s BLEED starts after quest completion; selecting it at level 1 is
  not immediate access to the reward. Life Tap and Blood Rage are alternative starters.
- Capture author reasoning in context/conversation-quotes.md. POWER has distinct
  BLEED, damage and fuel needs. Puncture offers fuel independent of extra SPECIAL
  charges/cooldown; Reserve offers form access across builds. Boss/pack coverage
  and low-investment late POWER remain open. Do not add mechanics without a request.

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
