> **Latest direction, 30 November:** See [current-0.4.12.md](current-0.4.12.md). Reserve now gives +20/30/40/50% capacity and generation; its TRAIT reset and BR-READY-01 are superseded. Boiling regeneration replenishment and a new Life Tap POWER guard are implemented but untested. Boiling’s 20% BLEED remains unfinished. Puncture and Reserve still need live tests. Older dated entries below are history.

# Open questions and the next working session

Current candidate: **0.4.12 resource rework**, implemented and package-checked,
not game-tested. [Scope, hash and source](../docs/releases/0.4.12-candidate.md).
Published baseline: revised 0.4.11. Blood Rage’s quest/BLEED and Seductive
Provocation’s boss status application are already author-confirmed.

## First: approved implementation still unfinished

**[BR-READY-01: preserve Reserve while TRAIT is ready](trait-readiness-handoff.md).**
The user requested this guard and explicitly deferred completion because the
game machine is unavailable. This requires native readiness data before coding;
it is not merely a playtest check. Gate both the reset and Reserve cooldown start.
The latest ZIP still spends ready-TRAIT procs. Its separate Onslaught timing
revision does not implement this guard.

## New gameplay to verify

1. **Puncture:** Each rarity grants 7/10/13/16 BLOOD per own kill without BLEED.
   Check single/multiple same-frame deaths, POWER orb and explosion kills,
   BLEED and summon credit, cap/overflow, unowned behavior and teammate kills.
   The old death explosions should be gone. Isolated bosses should not be
   treated as a dependable fuel source.
2. **Blood Reserve:** Full versus below-full BLOOD, normal versus Winged Form,
   20/17/14/11-second intervals, remaining full through cooldown expiry and form
   changes, talent/rarity changes, clear cooldown feedback. Maximum BLOOD returns
   to base 100 before other effects. Confirm TRAIT resets and Life Tap’s separate
   timer does not. Record useful versus wasted resets: currently the proc is spent
   even if TRAIT was already ready. A reliable remaining-cooldown condition is not
   mapped in the available source; do not invent one or promise it exists.
3. **Mass Punishment:** Equal-stat MP with/without Cruel should share per-hit MP
   damage; ordinary Cruel retains its bonus. DASH/DEFENSE should still shortcut
   to the finisher with native hit budget, area and effects.

4. **Onslaught 6-second window:** DASH between 3 and 6 seconds after SPECIAL,
   expiry at 6 seconds, indicator expiry, one-use consumption, repeat SPECIAL
   refresh and both forms. This extension is package-checked, not game-tested.

## Inherited open checks

- **Life Tap during POWER:** verify fresh input pays once and preserves the same
  orb/channel. Also test refused input and ordinary TRAIT transformation. Animation
  removal is already confirmed; channel continuity is a separate question.
- **Onslaught:** check Crimson against scenery and no armed indicator on ATTACK.
  Rush, Winged Form, rarity ratios and DASH indicator were author-confirmed.
- **Impalement:** compare blood spending and damage scaling in both forms.
- Optional fast-level helper and multiplayer remain unvalidated. Both testing
  config options stay off by default; short-quest progression is confirmed.

## Design evidence to collect

Use the [rubric scorecard](../docs/rubric-scorecard.md): package hash, difficulty,
level, starter, ultimate, talents/rarities, items/stats, day/night, solo/team and
encounter. Compare ordinary level-6–9 POWER drafts with Puncture versus SPECIAL
refill investment. Add Reserve separately to avoid assuming every new pick is
required. Compare weak packs, dense packs and isolated bosses; record health
paid, forced refills, form uptime, wasted resets, clear time and safety.

Check Bat Master + low-investment POWER late game separately from a completed
Blood Rage build. Strong dedicated POWER does not establish starter-independent
utility. Watch whether the leading DEFENSE route gains more than weaker paths.
The [current B projection](../docs/design-rubric.md) is a stopping point for more
mechanic additions, not a claim that all goals have been proven.

## Alternatives and missing context

Boiling Blood’s paid-Life-Tap trigger is prepared as an optional builder flag,
excluded from this ZIP. Other community ideas stay alternatives unless explicitly
selected. No original build-video URLs, dates or exact patches were supplied;
keep pictured builds separate from the author’s preferred substitutions. Do not
infer identities from screenshots or present quoted damage arithmetic as measured DPS.
