# Open questions and the next working session

## 29 November: next batch under assessment

Seductive Provocation stays as shipped: the author finds boss eligibility and
midgame status/stagger useful despite awkward activation. The completed-moving-
dash idea is parked. Blood Reserve's full-BLOOD normal-form TRAIT reset
(20/17/14/11-second internal cooldown), Boiling Blood from Life Tap, and additive
Mass Punishment/Cruel Strike bonuses are the selected next candidates. The author
requested a power-curve assessment **before implementation**. Published gameplay
remains 0.4.11; the capacity bonus has not yet changed.

Read the [combined power-curve assessment](../docs/power-curve-assessment.md) for the corrected 5.2 example,
remaining rules, mutually exclusive starters and the uninvested-POWER gap.
Earlier statements that no next candidate was selected are historical.


Current baseline: revised 0.4.11. These are the unresolved items, not a request
to retest already-confirmed Blood Rage or Seductive Provocation behavior.

## Remaining release checks

1. **Life Tap during POWER:** in Winged Form, spend BLOOD, wait for cooldown,
   hold POWER, then freshly press TRAIT. Verify one health payment, BLOOD recovery,
   and continued movement/damage from the **same orb**. Hold TRAIT past cooldown
   to check that it does not repeat. Check ordinary activation outside POWER,
   cooldown refusal and insufficient-health refusal. Preserve ordinary TRAIT
   transformation behavior.
2. **Revised palette/capacity:** inspect native Crimson readability against real
   scenery; confirm Blood Reserve capacity is 120/125/130/135 from base 100 and
   supplies no movement-speed modifier. These are package-checked changes with
   no separate playtest of the revised archive.
3. **Onslaught UI:** confirm ATTACK no longer shows an armed Onslaught indicator.
   Existing DASH indication, trigger and rarity ratios are already confirmed.
4. **Puncture coverage:** check each Carmilla BLEED source, rarity damage and the
   current-rarity card. Keep the confirmed fire visual. Exact past crash cause
   remains unknown; no inference should be presented as a proven diagnosis.
5. **Impalement:** compare BLOOD before/after and damage in both forms. Winged Form
   should preserve available BLOOD while retaining its scaling; normal form spends it.
6. **Optional helper:** verify fast-level startup. Both config options default off;
   short-quest progression/reward is already confirmed.

Multiplayer remains unvalidated and is outside the current private-game handoff.
For a useful regression record, capture form, rarity, config options, input
sequence, observable result and the RSMM log from that run. Avoid conflating an
older log with a test of 0.4.11's new Life Tap route.

## Before choosing the next rework

- Measure Cruel Strike alone, Mass Punishment alone and their combination at
  equal stats and elapsed time. Separate final-hit damage, multiplier effects,
  shortcut frequency, 360-degree area and DASH mobility. The quoted arithmetic
  is not sufficient to establish the engine formula.
- Compare full ATTACK combos with DASH → finisher loops. A focused correction
  should avoid making ordinary Cruel Strike weaker just to fix the combination.
- Reassess any shared sustain/status/resource buff against the author's
  DEFENSE + ULTIMATE 10, SPECIAL 8, POWER 4 baseline. The leading route may benefit
  from the same buff more than the weaker route.
- Evaluate starter opportunity cost against Bat Master's traversal/scouting/
  stealing utility, not only single-target damage. Modded Blood Rage working
  correctly does not by itself establish that it beats that opportunity cost.
- Ask whether a POWER improvement helps an uninvested late-game cast, a dedicated
  build, or both. The user's goal explicitly includes the uninvested case.
- Keep health/BLOOD costs, night healing reduction and absence of base armor/
  shields meaningful. Do not solve the gap with an unrestricted self-funding loop.

## Missing source information

The original build video URLs, titles, dates and exact patches were not supplied.
No complete updated ten-slot SPECIAL or POWER loadout was specified; preserve the
pictured lists and the author's stated substitutions separately. Community
message times were supplied without calendar dates. No creator identity is inferred
from a face visible in a screenshot.

## Not selected

Blood Reserve remains vanilla. The sixteen community ideas and earlier four
recommendations are a menu for discussion, not implementation instructions. No
new nerf, trigger, resource return or proc rate is approved by publishing this site.
