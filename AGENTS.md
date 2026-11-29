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

- Read docs/power-curve-assessment.md before gameplay work. The user requested
  assessment before implementing the three selected candidates. No new gameplay
  assets were changed; the published baseline is still 0.4.11.
- Keep Seductive Provocation as shipped. Its midgame status/stagger and boss value
  are useful in the author's playtests; the moving-dash-end idea is parked.
- Candidates: full BLOOD in normal form resets TRAIT at most once every
  20/17/14/11 seconds; Boiling Blood also responds to paid Life Tap; additive
  Mass Punishment/Cruel Strike bonuses preserving standalone behavior.
- Do not assume whether Blood Reserve retains capacity; the assessment assumes
  replacement and explicitly records that unresolved implementation rule.
- Use the author's corrected 5.2 total Mass Punishment model for illustrative
  arithmetic: 35 × 5.2 × 2.75 = 500.5 versus 35 × (1 + 4.2 + 1.75) = 243.25.
  Preserve the original community quote with the later correction attributed.
- Life Tap and Blood Rage are alternative starters. Do not add their proposed
  benefits together as a normal single-build synergy.
