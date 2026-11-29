# Power-curve assessment — 29 November 2026

> **Later decision, 29 November:** The author selected removing Cruel Strike’s
> damage bonus from MP entirely, with the vanilla shortcut retained. That fix is
> now in the [0.4.12 candidate](releases/0.4.12-candidate.md), package-checked but
> not game-tested. The additive assessment below is historical. In its isolated
> example, the selected option gives **182 instead of 500.5** per hit (63.6% less),
> not 243.25. Up to 12 MP hits remain possible in the discussed 12-attack example;
> no shortcut, hit-count or cooldown change was selected. Broader resource-loop
> analysis remains useful, but Blood Reserve and Boiling Blood are not included
> in this focused candidate. This percentage is not a measured full-build nerf.


**Assessment before implementation.** Published gameplay remains 0.4.11. The
three changes below are the author's intended next batch, held for this design
assessment. Seductive Provocation is explicitly being kept as it is.

## Judgment

This is progress toward the design goals, especially reducing the late-game
outlier and supporting alternative resource loops. It does not yet complete the
specific goal of making an uninvested POWER useful late game. More opportunities
to cast a weak ability are not automatically a reason to choose it over another
ability. Treat this batch as a focused iteration, not proof of final balance.

## Author's current direction

- **Seductive Provocation:** keep the current stationary activation and boss
  eligibility. The author finds it awkward but meaningfully useful for midgame
  status application and stagger. The moving-dash-end proposal is parked.
- **Blood Reserve:** full BLOOD in normal form refreshes TRAIT cooldown, at most
  once every **20/17/14/11 seconds**. Analysis below assumes this replaces the
  capacity bonus; retention versus replacement still needs an explicit rule.
- **Boiling Blood:** a successfully paid Life Tap should also trigger the existing
  regeneration effect. This request does not select the older broader proposal
  to rewrite every sustained-health-use or refresh rule.
- **Mass Punishment + Cruel Strike:** make the two bonuses additive with one
  another, preserving their standalone behavior. Do not silently change unrelated
  damage multipliers or Cruel Strike's ordinary finisher.

## The corrected damage example

The author supplied this correction to the earlier community example:

> 35 x mass punishment multiplayer 5.2 (make mass 183 ) add Cruel Strike (175%) now it’s 500

Using **5.2 as Mass Punishment's total multiplier**, and **+175%** as a **2.75×**
Cruel Strike multiplier:

| Isolated illustrative hit | Calculation | Damage |
| --- | --- | ---: |
| Mass Punishment without Cruel Strike | 35 × 5.2 | 182 |
| Current multiplicative combination | 35 × 5.2 × 2.75 | 500.5 |
| Proposed additive bonuses | 35 × (1 + 4.2 + 1.75) | 243.25 |

The additive combination loses **51.4% of this hit's damage**. Cruel Strike still
adds roughly **33.7%** over the 182-damage Mass Punishment hit, in addition to
finisher access. The area coverage and DASH shortcut remain. This is a substantial
interaction nerf, not the removal of the combo's entire identity.

“183” is approximate in the supplied quote; 35 × 5.2 is exactly 182. The original
Heredos quote remains verbatim in the transcript, with this later correction
attributed to the author. These calculations isolate two bonuses: they do not
model crits, other stats, armor, target count, cast frequency or total build DPS.

The official card fetched on 29 November says Mass Punishment deals 420% at
Legendary and Cruel Strike adds +175%. Card wording alone does not prove the
engine's base-versus-bonus convention. The table deliberately uses the author's
corrected 5.2 model; the actual damage operation must be traced before coding.
Do not label this a measured 51.4% nerf to the entire build.

## Blood Reserve: useful, but only when cooldown is the bottleneck

This gives ordinary resource generation a purpose beyond storing more fuel:
refill BLOOD in normal form, then regain access to Winged Form. It can benefit
POWER without requiring Blood Rage, and can support SPECIAL, DEFENSE, TRAIT
activation talents and the already-reworked Winged Form Impalement.

Let **B** be the time to refill to full, and **C** the remaining TRAIT cooldown
when normal form begins. Without the talent, readiness takes max(B, C). With an
available reset, readiness can take B. The time saved is max(0, C − B).
For illustration, refilling in 4 seconds with 12 seconds of cooldown remaining
saves 8 seconds. Refilling in 14 seconds with 12 seconds remaining saves nothing.
These are example inputs, not measured Carmilla timings.

Consequences:

- It helps quick-refill builds most. SPECIAL-oriented play may gain at least as
  much as POWER; the 8/10 route can benefit alongside the 4/10 route.
- It does little for a weak run that cannot fill BLOOD before TRAIT naturally
  returns. It fixes a cooldown bottleneck, not BLOOD generation or damage.
- More Winged Form also means more of its other benefits, including mobility and
  night crit uptime. This is broader than a POWER-only improvement.
- Life Tap prolongs the current Winged Form, while Reserve helps enter the next
  one after returning to normal. They cover different parts of the cycle; they
  are not an automatic multiplicative uptime combination.
- The internal cooldown limits repeat resets, but 20/17/14/11 seconds is not a
  direct translation into four equivalent tiers of damage or form uptime. Its
  start time and whether it runs during Winged Form affect actual value.

If capacity is replaced, BLOOD returns to the base maximum instead of
120/125/130/135 with the talent. That loses stored fuel and the extra available-
BLOOD scaling for Impalement. Faster access is a trade for reserve size, not a
pure buff to every use of BLOOD. If capacity is retained, the reset is an added
buff but the larger full-BLOOD threshold takes more generation to reach.

Implementation details to settle later: require an actual cooldown to reset so
the proc is not spent on an already-ready TRAIT; decide how already-full BLOOD
behaves when eligibility returns; keep the reset normal-form-only and distinct
from Life Tap's cooldown. Do not infer these rules merely from the word “full.”

## Boiling Blood: coherent, deliberately narrower

Adding the successfully paid Life Tap event makes the relationship legible:
spend health for BLOOD, receive some recovery, sustain the next sequence. It
makes a currently disconnected pair useful and improves Life Tap's opportunity
cost against Bat Master. Retain Boiling Blood's existing +3/4/5/6 regeneration
strength initially; do not silently turn this into permanent refresh or stacking.

**Life Tap and Blood Rage are alternative starters.** In a normal one-starter
run, this new interaction does not stack with the modded Blood Rage quest reward.
The package creates two different routes: Blood Rage supplies POWER BLEED;
Life Tap + Boiling Blood supplies resource sustain. Boiling Blood's existing
health-fuel trigger can still serve other starters, but this proposed addition
specifically benefits the Life Tap route.

This is therefore a meaningful two-talent connection, not a universal buff to
Carmilla's midgame or every POWER build. Life Tap currently costs 15% maximum
health and has a 10-second cooldown. Compare actual regeneration received with
that payment by day and night, including relevant existing healing bonuses.
Do not remove reduced night healing or assume the net trade remains costly
without observing it. A comfortable refund is different from a self-funding loop.

## All changes together against the four goals

| Goal | Assessment of 0.4.11 plus this batch |
| --- | --- |
| Reduce outliers while preserving standalone choices | **Direct progress.** Additivity targets the problematic pair while preserving each talent alone. The shortcut and area coverage remain strong and still need evaluation. |
| Smooth the curve without Cruel Strike + Mass Punishment | **Meaningful but conditional progress.** Seductive provides shared status/stagger; Onslaught gives SPECIAL → DASH damage; Puncture rewards BLEED deaths. Reserve adds form access for fast refill loops, and Boiling improves a Life Tap route. Talent availability and starter choice still matter. |
| Make uninvested POWER useful late game | **Only partial, indirect progress.** Winged access and sustain make it easier to use, and shared VULNERABLE helps. Blood Rage supplies a real BLEED role but requires a particular starter and quest. No starter-independent late-game reason to choose a lightly invested orb has been established. |
| Respect deliberate limitations | **Mostly aligned.** No new armor/shields; health/BLOOD remain central. Preserve night healing reduction, genuine payment and regeneration timing. Reserve can reduce form downtime and Boiling can reduce net health cost, so these limits need a live check rather than a verbal promise. |

Other 0.4.11 contributions matter: Impalement already received a Winged Form
resource-cost improvement, so alternative ultimate routes have not been left
wholly untouched. Life Tap's animation removal improves execution; full POWER
continuity still needs a result. Puncture is primarily a pack/death payoff, not
a general answer to single-boss damage. Seductive's boss status support benefits
multiple routes, including the strongest one. Onslaught and Puncture benefits
should not be added to every build as though every talent were selected at once.

## Expected shape, not a numerical prediction

- **Early:** broadly the same strong foundations. New support picks can improve
  particular runs as they are acquired, but Bat Master's map advantage remains.
- **Middle:** more useful recovery/form-access options, especially for Life Tap
  or quick-refill paths. Improvement is conditional, not a guaranteed lift to
  every weak draft.
- **Late:** a lower peak for the dominant finisher interaction, with the shortcut's
  mobility/area intact. Alternatives become relatively more attractive; actual
  alternative damage only rises where their own new interactions apply.

Do not relabel the author's 10 / 8 / 4 baseline with invented post-patch ratings.
A lower dominant peak does not require a matching damage buff to every ultimate.
The design aim is viable choices and a reasonable run curve, not conserving the
old strongest build's total output through compensation elsewhere.

## Recommended next evaluation

Keep this as a small iteration. Evaluate the combined build at level 10+ and the
new support loops at levels 6–9, separately from an ordinary Cruel Strike build.
Use comparable stats and encounters. Record how often Reserve actually removes
waiting, how much Life Tap health is recovered, and whether POWER is worth using
without Blood Rage or dedicated POWER talents. Include pack and boss encounters.
If that last case still lacks a job, the remaining design work should address
base/low-investment POWER's late-game utility or scaling without needlessly
inflating its already-strong early game. No specific fourth change is selected.

## Sources

- Author's 29 November decisions, corrected example and earlier 10 / 8 / 4 build
  baseline: preserved in the [conversation archive](https://github.com/JWZY/carmilla/blob/main/context/conversation-quotes.md).
- [Current 0.4.11 handoff](https://github.com/JWZY/carmilla/blob/main/context/0.4.11-handoff.md).
- [Official Carmilla cards](https://buildmaker.ravenswatch.com/api/game-heroes/carmilla?lang=en),
  fetched 29 November; [selected reference snapshot](evidence/assessment-2026-11-29.json).
- The projected effects above are design analysis, not gameplay measurements.
