# Decisions and evolution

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


This is an ordered account of the working conversation, not a dated changelog for
every message. Where the source provides no timestamp, none is invented.

## Gameplay decisions

| Topic | Earlier request or experiment | Current decision at 0.4.11 |
| --- | --- | --- |
| Seductive Provocation | Proc at the end of moving DASH; keep existing internal cooldown. | Stationary DASH can affect bosses, player-confirmed. Moving-dash-end activation remains unshipped. |
| Blood Reserve | Replace capacity with 10/15/20/25% ATTACK speed above 50% BLOOD, then change it to MOVE SPEED. | Both speed experiments retired. Restore vanilla +20/25/30/35% maximum BLOOD. Mobility already has enough strength. |
| Onslaught trigger | Connect SPECIAL to the next DASH. | Next DASH within 3 seconds after SPECIAL. |
| Onslaught damage | Use a fraction of SPECIAL bite damage; later explicitly reject copied talent effects. | Dedicated damage at 30/40/50/60% of base bite, 15 stagger at every rarity, no one-second hit-stun. |
| Onslaught indicator | Move armed state from ATTACK to DASH; initial blood-gauge recolor looked too pink. | Crimson selected and packaged: #B00924 / #E32636 / #650719. Indicator and scaling confirmed; revised palette's native appearance still open. |
| Life Tap | Remove activation interruption while keeping regular TRAIT animation/channel. | Animation removed and confirmed. Fresh mapped TRAIT press during POWER uses a separate 0.4.11 route; same-orb continuity still needs a live result. |
| Blood Rage reward | Replace explosion-only multiplier with total 20/25/30/35 BLEED on orb and explosion. | Later release supersedes fixed totals: 40/50/60/70% of hit damage as BLEED over 5 seconds. Quest and reward confirmed correct. |
| Razor Claws | Add baseline +15% ATTACK speed to existing effect. | Reverted; vanilla behavior. BLEED → BLOOD generation is a separate, unapproved idea. |
| Impalement | Stop consuming BLOOD in Winged Form. | Implemented; preserve +1% damage per available BLOOD. Normal form still consumes BLOOD. Dedicated live comparison remains open. |
| Puncture | Rework to BLEED death bursts; experiment with orb-themed visual. | 2/2.5/3/3.5× base damage using restored Explosive Fire visual without Ignite. Orb visual reverted after crashes; exact cause unproven. |
| Version | Earlier work was held at 0.4.3. | Work on the other machine advanced to 0.4.11. Do not rebuild or publish an old candidate. Latest palette/capacity revision stays 0.4.11. |

## Website decisions

- Keep all 78 talents in one comparison table by ability, with repeat appearances
  when a talent directly affects more than one section.
- Keep the three base kits side by side. Ability shorthand: ATK, PWR, TRT, DSH,
  SPL, DEF, ULT; Passive is separate.
- Carmilla's tier page has S/A/B/C/D/Unranked rows and ability columns. No ranks
  are preassigned. Copies of a talent share one stored rank.
- Heartbreak, Mistress of Pain and Mass Punishment are ULT-only; Cruel Strike is
  DSH-only; Injection is SPL-only. These are explicit user grouping overrides,
  not claims that all mechanical connections vanished.
- Carmilla's red focus names: Heartbreak, Mistress of Pain, Boiling Blood,
  Blood Reserve, Onslaught, Seductive Provocation, Puncture. Aladdin's: Dream
  Scimitars, Sand Vortex, Spinning Strikes. Red means rework interest, not rank.
- Working read, Sources/session notes and the Onslaught color-study page were
  removed at the author's request. Context belongs in repository records and
  existing relevant pages; do not recreate those removed pages automatically.
- Preserve `carmilla-tier-list-v1`. Rankings remain local to a browser origin;
  publishing the site does not transfer localhost rankings or publish them.
- Build baseline is now recorded as 10 / 8 / 4. Keep pictured picks distinct
  from today's preferred starter/ultimate substitutions.

## Still proposals

The sixteen ideas in [rework-context.json](../docs/rework-context.json) are grouped
by POWER/TRAIT, BLOOD economy, TRAIT uptime, BLEED/sustain, and finishers/movement.
Life Tap during POWER already has an implementation path, with continuity open;
the other ideas are alternatives or concepts unless explicitly covered by the
current release contract.

The [earlier recommendations](../docs/recommendations.md) explore Boiling Blood
health-spend regeneration, completed-dash Seductive activation, a POWER/Heartbreak
bridge and a capped Mistress of Pain BLOOD return. They are not approved changes.
Broad status, sustain or resource buffs must be checked for disproportionate
benefit to the already dominant DEFENSE + ULTIMATE route.

Blood Reserve stays vanilla for now. Onslaught and Puncture already have major
reworks; evaluation of their current role takes priority over another mechanic.
The selected MP exception is documented above. Community numbers remain illustrative,
not a validated full-build damage formula.

## 29 November: reusable rubric requested

The author asked for a reusable letter-grade assessment of the whole package
assuming the proposed Blood Reserve reset, including POWER across the run,
theme, the late spike, midgame weakness and the fewest-changes principle. The
[rubric](../docs/design-rubric.md) separates four core outcomes from five supporting
qualities and records an overall B design projection. No gameplay was changed.
The reset replacing capacity is an explicit modeling assumption, not an answer
to the still-open implementation question. A blank scorecard is downloadable.
