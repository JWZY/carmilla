> Historical iteration. Current 0.4.11 restores Blood Reserve to vanilla +20/25/30/35% maximum BLOOD, packages Crimson for Onslaught, and records Blood Rage’s 40/50/60/70% per-hit BLEED reward as player-confirmed. Use docs/carmilla-workbench/releases/0.4.11.md and tools/carmilla_rework/revise_0411.py for the current package; the recipe below is superseded.

# Blood Rage BLEED reward — implementation boundary

Requested on 26 November 2026. **Not implemented in 0.4.5.** The existing reward
and card remain intact until the replacement can be wired to the real hits.

## Approved design

- Replace the completed-quest reward's 80/100/120/140% POWER explosion bonus with
  **20/25/30/35 total BLEED damage**, Common/Rare/Epic/Legendary.
- Apply BLEED through both orb channel hits and the explosion.
- The user explicitly chose total damage over the BLEED duration, not damage
  per second and not a percentage of the triggering hit.
- The quest's original progress and general-DMG gain are outside the requested
  replacement. Preserve them. Retain the existing qualifying-action rule unless
  the user changes it; this is an implementation assumption, not a new decision.
- Resolve normal BLEED duration, refresh/stack behavior and its amount units from
  the actual status implementation before converting the approved totals into
  an engine amount. Repeated channel contacts must follow that policy, not an
  invented fixed tick count. Whether already-active orbs refresh the completion
  gate at runtime also needs inspection.

## Verified in the supplied hero entity

| Role | Component |
|---|---|
| Talent ownership | `Skill Power Quest` |
| Quest completion | `State Skill Power Quest Complete` |
| Progress counter | `Skill Power Quest Proc Counter` |
| Quest threshold | `Skill Power Quest Count` = 20 |
| Required hold | `Skill Power Quest Min Hold Time` = 1 second |
| General-DMG gain | `Skill Power Quest Value Per Proc` = 0.5; counter-driven modifier retained |
| Existing explosion bonus | `Skill Power Quest Damage Multiplier Selector` = 0.8 / 1 / 1.2 / 1.4 |
| Existing bonus output | `Skill Power Quest Complete Explosion Damage Multiplier Value` |
| Current qualification | `Skill Power Quest Complete Proc Condition` |
| Channel impact notification | `POWER_ORB_CHARACTER_IMPACT_ATTACK Event Listener` |
| Explosion impact notification | `POWER_ORB_CHARACTER_IMPACT_EXPLOSION Event Listener` |
| Card formatting | `Skill String Desc Power Quest`; reward argument currently reads the explosion selector |

The qualification tester's owned subobjects read talent ownership, quest
completion, `Primary Ability Has Used Blood Flag`, and the hold chronometer
against the minimum hold time. Do not replace that with ownership alone.

Both hit listeners invoke hero-side events that run the quest proc tester.
They do not provide a verified hit-target collector in these supplied records.
Adding a modifier to those events would not establish that it reaches the
enemy the orb hit. Recreating an area attack on the hero could hit extra enemies
or miss the orb's actual targets, so it is not an equivalent implementation.

## Required source data

1. `EntitySettings/Heroes/Hero_Carmilla/Hero_Carmilla_Power_Orb.entity.ot.EntitySettingsResource.gen`
   — channel/explosion damage records, their effect lists, owner readers and
   startup wiring. The repo's existing corpus-based test identifies a channel
   damage record named `Attacking Damage`, but the cooked file is absent here.
   Do not infer the explosion record's name or GUID.
2. `EntitySettings/Character_Common/Character_Common.entity.ot.EntitySettingsResource.gen`
   and relevant inherited/status data — native BLEED behavior and duration,
   plus the SDK's independent BLEED donor (`Shatter Applies BLEED Modifier`).
   Carmilla has local BLEED modifiers, but their hero-stat formulas are not the
   requested flat total and their presence alone does not establish tick units.

Both direct corpus reads returned unavailable. The original supplied mod and
0.4.4 ZIP contain only the main and Update6 Carmilla entities, not the orb.
The existing `tools/carmilla_rework/export_data.py` collects Carmilla entities
and shared character data on a machine that has them; a full game executable
or save file is not needed.

## Implementation sequence when those files are available

1. Resolve both real enemy-hit records and their native effect paths, including
   any update overrides. Preserve damage, crit, targeting and quest callbacks.
2. Create a quest-completion/qualification gate and a rarity-selected BLEED
   amount with the proper total-to-native-unit conversion. Read them from the
   owning hero into the orb through the SDK's normal owner-reader mechanism.
3. Append one gated native BLEED debuff per hit record, applied to the hit target.
   Reuse an appropriate native modifier; do not use a second direct damage hit.
4. Remove the old explosion reward at its dedicated output only after the new
   status path exists. Preserve base explosion damage and general-DMG progression.
5. Update card text and formatting together to show absolute totals, not a
   percent value. Keep the 20/25/30/35 rarity order consistent.
6. Validate channel-only, explosion-only and combined contact; pre/post quest;
   all rarities; repeat hits, expiration, death and talent removal. Check whether
   Injection reuses the same orb and qualification rules before claiming it gets
   this reward. Test real BLEED-dependent talent interactions in game.
