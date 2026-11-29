# Open questions and the next working session

## 29 November: Mass Punishment candidate implemented

The author selected removal of **Cruel Strike’s damage bonus from Mass Punishment
only**, retaining the vanilla combo-finisher shortcut and standalone Cruel Strike
bonus. This replaces the earlier additive-stacking proposal. See the
[0.4.12 candidate](../docs/releases/0.4.12-candidate.md) for scope, package checks and live-test cases.
Published gameplay remains **0.4.11**; the candidate is not yet game-tested.

Blood Reserve’s full-BLOOD normal-form TRAIT reset (20/17/14/11 seconds) remains
pending the capacity-retention rule and precise reset wiring. Boiling Blood’s
paid-Life-Tap trigger is prepared as a separately tested builder option; it is
not in the focused MP candidate. Seductive Provocation stays as shipped.
Earlier statements that nothing was selected or that additivity was selected
are historical.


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

Blood Reserve remains vanilla in the focused MP candidate. The sixteen community
ideas and earlier four recommendations remain alternatives unless covered by a
later explicit author decision. Publishing the site alone did not approve them.
