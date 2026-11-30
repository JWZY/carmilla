# Carmilla basic ATTACK reference

Baseline checked 30 November 2026 against 0.4.11. Normal claw ATTACK (Tearing), without talents,
items, critical hits or target mitigation. Damage is the level-1 baseline;
these are decoded/reference values, not a new in-game measurement.

| Hit | Base damage | BLOOD generated | Stagger |
| --- | ---: | ---: | ---: |
| Each of the first four hits | 6 | 2 | 2 |
| Fifth hit / finisher | 24 | 4 | 8 |
| Full five-hit chain, all hits connecting with one enemy | 48 | 12 | 16 |

The chain has three animation steps: two hits, two hits, then the finisher.
The finisher is +300% damage, meaning 4× a normal hit. It contributes half
of the chain’s damage and stagger, and one third of its BLOOD.
These are not Blood Lash or Mass Punishment values, and the earlier
35 × 5.2 = 182 MP illustration does not describe the normal claw finisher.

## Updated 0.4.12 finisher

The author approved +25% to all three normal claw finisher values. The rebuilt
package now uses **30 damage / 5 BLOOD / 10 stagger**. First four hits stay at
**6 / 2 / 2**, so the whole chain is **54 / 13 / 18**. Its native bonus ratio
changes from +300% to +400%: a final 4× multiplier becomes 5×.
The current 0.4.12 archive has now been rebuilt and checked directly; these
new values are no longer inferred solely from source continuity. Live tests
are pending. [Package details](../docs/releases/0.4.12-candidate.md).

## Evidence and reproducibility

- Freshly downloaded the [published 0.4.11 ZIP](https://github.com/JWZY/RavenswatchModManager/releases/tag/carmilla-rework-v0.4.11).
  SHA-256: `386d67fc8df436c3446f1a12bb5f4ead72c77308e6d1645c2f8c461f5caf7b1e`.
- Read `assets/EntitySettings/Heroes/Hero_Carmilla/Hero_Carmilla.entity.ot.EntitySettingsResource.gen`
  using the repository’s `EntityFile` and `entity_fields`, including owned animation
  and arithmetic nodes. No assets were modified.
- `Basic Attack String Desc` specifies five attacks.
- `Basic Attack Anim Step 1` activates both Step 1 and Step 2 hit events;
  `Basic Attack Anim Step 2` activates Step 1 and Step 2 B hit events.
  The final animation has the separate finisher event.
- `Basic Attack Damage Default Multiplier Value`: 0.6. At the standard level-1
  damage basis of 10, this is 6 damage. The SDK’s `hero_kit._attack_tuning_of`
  converts level-1 damage to this multiplier with `damage / 10.0`.
- `Basic Attack Damage Finisher Multiplier Ratio Value`: 3, used as an additive
  bonus to 1 before multiplying the regular attack coefficient: 0.6 × (1 + 3) = 2.4.
- `Blood Gain Default`: 2. `Blood Gain Basic Attack Finisher`: 4.
- `Basic Attack Stagger Selector Default`: ordinary hit 2, finisher 8.
- The released Update6 entity has no overrides for these normal claw damage,
  BLOOD or stagger components. Its 6/12 BLOOD values belong to Blood Lash.
- The earlier six-second Onslaught candidate did not edit the claw values.
  That archive was unavailable during the original reference check. The later
  finisher revision is explicitly different and has been inspected directly.

The historical [decoded base entity](../docs/evidence/Hero_Carmilla.json) retains
these named components. The new published-archive check confirms their values
were retained through 0.4.11; the old snapshot alone is not current-release proof.
