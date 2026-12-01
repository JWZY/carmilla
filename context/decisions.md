> **Latest direction, 1 December:** See [current-0.4.12.md](current-0.4.12.md). Boiling changes only regeneration replenishment: no Life Tap trigger, and BLEED is deferred outside this release. Reserve is +20/30/40/50% capacity and generation; the TRAIT reset is retired. Life Tap POWER, Puncture, Reserve and regeneration need live tests. Older dated entries below are history.

# Decisions and evolution

## 30 November: claw finisher revision published for testing

[0.4.12 prerelease](https://github.com/JWZY/RavenswatchModManager/releases/tag/carmilla-rework-v0.4.12) adds **25%** to normal claw finisher damage,
BLOOD generation and stagger: **30 / 5 / 10**, formerly **24 / 4 / 8**.
First four hits remain unchanged; full chain **54 damage / 13 BLOOD / 18 stagger**.
Values are level-1 baselines. Blood Lash/MP and Heartbreak retain their own values.
The native attack-card formulas follow the new ratio and BLOOD value.

Version remains 0.4.12. **45 focused checks passed**, lint 0 errors / 1 inherited
material warning. New gameplay remains untested. BR-READY-01 is still unfinished;
Boiling Blood from paid Life Tap remains excluded. 0.4.11 is the stable baseline.
Source: [96ed7576](https://github.com/JWZY/RavenswatchModManager/commit/96ed7576266c2beaef12420d147c27f921f44296).
Current ZIP SHA-256: `1e46e20c5cf97c22b053b8db5255d6924122bc0cba1a830bf9ede315e62af499`.
[Current notes](../docs/releases/0.4.12-candidate.md). Earlier dated entries below
retain the package state and hashes from their own revision.

## 30 November: Onslaught window extended to six seconds

The current **0.4.12 candidate** now arms Onslaught for **6 seconds**, up from 3.
The next DASH still consumes it; damage, effects, stagger and trigger wiring are
unchanged. In-game timing checks remain open. **43 focused package checks passed.**
Source: [05df10bb](https://github.com/JWZY/RavenswatchModManager/commit/05df10bb5504d96a13795f7e3c382fcd0afcf89f).
Current ZIP SHA-256: `2fd9fc77193c9e393a3b68e576739952a13690d871327cbcb60599184f6d511e`.
The previous resource ZIP is preserved as `carmilla-rework-0.4.12-before-onslaught-6s.zip`.
Blood Reserve's ready-TRAIT guard remains **approved but unfinished**.
Published gameplay remains 0.4.11; three-second references below describe earlier
packages, not this candidate.

## 30 November: useful-reset-only Reserve approved, implementation deferred

Blood Reserve must preserve its proc when transformation TRAIT is already ready.
The author asked to flag this as unfinished for an agent with game-file access.
[BR-READY-01 handoff](trait-readiness-handoff.md) records the missing evidence,
exact code location and acceptance cases. No speculative getter or timer was
added; the existing package and rubric grades are unchanged. This is an approved
implementation task, not another design option.

## 29 November: resource candidate implemented

The latest [0.4.12 candidate](../docs/releases/0.4.12-candidate.md) adds **Puncture: 7/10/13/16 BLOOD per kill**
and **Blood Reserve: full BLOOD in normal form refreshes TRAIT every
20/17/14/11 seconds**, alongside the MP-only exclusion of Cruel Strike’s damage
bonus. The vanilla finisher shortcut remains. Puncture replaces death explosions;
Reserve replaces capacity. **Implemented and package-checked, not game-tested.**

The ZIP is `carmilla-rework-0.4.12.zip`, SHA-256
`cbc8051d9bf1be56974a3bbde7d3dd2018336ffd1a8e4ea81ac41ff54a4e6c3f`.
Source commit: [6be57642](https://github.com/JWZY/RavenswatchModManager/commit/6be57642).
All 41 focused checks passed; lint has 0 errors and 1 inherited material warning.
Public gameplay remains **0.4.11**. Boiling Blood’s paid-Life-Tap trigger is an
optional builder flag, excluded from this package. Seductive stays as shipped.

Reserve currently spends its proc even if TRAIT is already ready. Life Tap’s
separate cooldown timer is unchanged in the data; actual reset behavior still
needs a live test. The [updated rubric](../docs/design-rubric.md) stays **B overall** and preserves
the previous snapshot: stronger midgame/fuel reasoning, with low-investment late
POWER and live resource-loop validation still outstanding.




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

The published 0.4.11 baseline kept Blood Reserve vanilla. The later resource
candidate supersedes that choice for 0.4.12 and replaces Puncture’s death explosions.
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

## 29 November: resource implementation and author rationale

The author explicitly selected Puncture BLOOD per kill and the full-BLOOD
normal-form Reserve reset, then explained the design as fewer required POWER
ingredients: completed Blood Rage supplies BLEED; Furious Tempest/Flesh Rip
supply damage; Puncture offers fuel instead of compulsory SPECIAL investment.
Reserve supports form access across builds; Onslaught rounds out SPECIAL’s area
coverage. [Original wording](conversation-quotes.md) is preserved separately.

Both are in the new default 0.4.12 candidate, with Reserve replacing capacity.
The MP-only candidate and previous rubric snapshot remain preserved. The new
rubric keeps its standards, raises midgame to B and connections to A−, and holds
overall B because low-investment late POWER remains C+ and gameplay is untested.
Reserve can waste its proc on ready TRAIT; the earlier contrary assumption was
not implemented. Do not present that as an explicit author preference.

## 30 November — native-hook candidate

The supplied game data supports an untested POWER interruption guard patterned
on Kintaro and Boiling regeneration replenishment on expiry during continued
health sacrifice. Paid Life Tap now triggers Boiling by default. The 20% BLEED
effect remains unfinished pending hit exclusions and coverage; it is not in
the tooltip. No playtest or rubric grade change is claimed. The candidate is
local only; older candidates and the public prerelease are preserved.

## 1 December — Boiling Blood limited to regeneration refresh

The author removed the Life Tap trigger as out of scope and deferred the BLEED
secondary effect. The builder no longer contains the trigger or optional flag.
The new local 0.4.12 candidate keeps expiry replenishment and the separate
Life Tap POWER guard. No rubric grades or playtest confirmations change.
