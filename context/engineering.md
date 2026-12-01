> **Latest direction, 30 November:** See [current-0.4.12.md](current-0.4.12.md). Reserve now gives +20/30/40/50% capacity and generation; its TRAIT reset and BR-READY-01 are superseded. Boiling regeneration replenishment and a new Life Tap POWER guard are implemented but untested. Boiling’s 20% BLEED remains unfinished. Puncture and Reserve still need live tests. Older dated entries below are history.

# Engineering handoff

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

## Approved implementation handoff — BR-READY-01

[TRAIT readiness guard: unfinished](trait-readiness-handoff.md). The existing
0.4.12 Reserve predicate checks full BLOOD, normal form and its own cooldown;
it does not check transformation TRAIT readiness. Native inherited ability/UI
getters or executable value dispatch are needed. The exporter now supports
`--ability-ui`; the detailed handoff has code markers and acceptance cases.
The original readiness handoff changed no gameplay. The subsequent Onslaught
revision is source `05df10bb`; Reserve’s unfinished status remains unchanged.

## Ownership and reproducibility

This repository contains the static workbench, source snapshots and durable
context. It is not a full mod builder. The original workbench export is pinned
by [provenance.json](../provenance.json) to source commit
`b7662e27859df23b576126945afc2b3b0635395e` in
[JWZY/RavenswatchModManager](https://github.com/JWZY/RavenswatchModManager).

The newer machine's full builder was not present in the source checkout.
[`revise_0411.py`](https://github.com/JWZY/RavenswatchModManager/blob/b7662e27859df23b576126945afc2b3b0635395e/tools/carmilla_rework/revise_0411.py)
is a narrow, hash-pinned archive revision tool. It consumes the original 0.4.11
ZIP, refuses an unexpected input or existing output, and applies only approved
Crimson/capacity changes. Use it from its original SDK repository, not this site
repo. Historical `build_fixes.py` recipes do not recreate the current release.

| Artifact | SHA-256 |
| --- | --- |
| Original 0.4.11 ZIP used as revision input | `9ac177ea80654192afe4eee048885a78a2eac8a223dc04b7f06765297e666c7e` |
| Revised published 0.4.11 ZIP | `386d67fc8df436c3446f1a12bb5f4ead72c77308e6d1645c2f8c461f5caf7b1e` |
| Saved release handoff asset | `50fb9375783a9017a0a2e6d7184ed86debc9f2cf764002eeac39b506e94e1c0d` |

The original release tag points at its own implementation commit, recorded in
`docs/rework-context.json`; that is distinct from the later workbench export
commit. The release ZIP was revised in place without changing version.

## Current gameplay wiring

**Life Tap.** Animation removal alone still used an ability controller that
interrupted POWER in player tests. 0.4.11 adds a fresh-press input state using the
mapped TRAIT control while POWER is active; it reuses talent/form/health/cooldown
eligibility and the native health/BLOOD effects. Outside POWER, the ordinary
controller handles activation. This is not a hardcoded keyboard shortcut. Holding
TRAIT through cooldown must not cause repeated payments. Only the Update6 Carmilla
entity changed between 0.4.10 and the first 0.4.11 package. Live same-orb continuity
is not established by graph checks.

**Puncture.** Preserve the restored native fire death effect. A previous swap fed
an orb particle through a victim-based fire setup while changing marker/death
event wiring. The fire effect reads scale from the victim; the native orb effect
expects its mesh/radius context. This mismatch is a hypothesis for reported
crashes, not an identified faulting instruction. Reversions were bundled, so the
cause cannot be isolated from those reports. Do not reintroduce it as a cosmetic
change without checking the required attachment context.

**Onslaught.** The rush is a dedicated damage event scaled from the base bite;
activating a full SPECIAL controller would risk inheriting effects that the author
explicitly rejected. The armed state lasts three seconds and is consumed through
DASH. Keep 15 stagger uniform and the former one-second hit-stun absent. The
existing trigger/rarity/indicator behavior has author confirmation.

**Blood Reserve restoration.** The native capacity state is re-owned by its talent
controller. Its 20/25/30/35 selector, maximum-BLOOD calculation and gauge inputs
are retained. Obsolete movement-speed states are detached and their modifier
zeroed. All thirteen text banks restore the capacity description under the
package's existing English-fallback convention. No threshold speed reward remains.

## Crimson rendering data

This is cooked UI/material data, not Lua drawing code. The local browser study
was an approximation, not the native game renderer.

- Hero UI: `EntitySettings/GameUis/Common_Ui/Life_Bar_Hero_Carmilla.entity.ot.EntitySettingsResource.gen`.
- State read: `Hero_Carmilla / Skill Attack Special Rush / Onslaught Armed for Dash`.
- `Onslaught Highlight Visible Tester` gates `Onslaught Highlight UI` in the
  inherited `Dash` slot, with armed-state, life-bar visibility and controller tests.
- `Dash Icon Color Selector` reads `Onslaught Icon Color Anim` when armed.
- Highlight texture: `FX/Textures/Other/UI_Dash_Glow.png`.
- Private material: `FX/Materials/UIFX_Carmilla_Onslaught_Glow.mat.ot.Material.gen`.
- Referenced shaders: `shaders/FX/Dt_2DUI_TexMul.px.ot`, `shaders/2DVertexShader.osl`.
- Supporting textures: `Square_White_Alpha50.png`, `Noise_B_50.png`.

| Parameter | Approved color | Stored RGBA, rounded |
| --- | --- | --- |
| `u_color` and armed fallback | `#B00924` | (0.690196, 0.035294, 0.141176, 1) |
| `u_color_b` | `#E32636` | (0.890196, 0.149020, 0.211765, 1) |
| Icon ramp low | `#650719` | (0.396078, 0.027451, 0.098039, 1) |

Ramp positions 0, 0.293051, 0.410876, 0.516616, 1 map respectively to highlight,
base, low, base, highlight. The inactive icon remains approximately #FFFCEE.
Timing, textures, gradients, scrolling and visibility logic are unchanged.
Original pink was approximately #FF0149 / #FF5DC4 / #BB1038.

The actual shader, mask, inherited artwork and textures were absent locally;
a browser cannot establish native blending, HDR/bloom, texture motion or final
appearance. [Extracted data](../docs/evidence/onslaught-0.4.11-visual.json) and
[rendering notes](../docs/onslaught-visual.md) preserve exact implementation context
without restoring the deleted color-study page.

## Validation boundaries

[Archive checks](../docs/releases/0.4.11-checks.json) record binary round-trips,
allowlisted member differences and RSMM lint: **0 errors, 1 known warning** for
the private material name absent from the vanilla map. All unrelated hero
components, Power Orb and Update6 entities, manifest, Lua and config stayed
unchanged in the Crimson/capacity revision. No game installation or saves were
modified by that revision workflow. Package validation is not a live playtest.

Older 0.4.2 component snapshots, partial dependency-check errors and 0.4.3–0.4.5
candidates remain historical. Unresolved dependencies in a partial asset export
are not themselves a count of gameplay defects. Do not merge old and current
confidence statements.

## Static site map

| File | Responsibility |
| --- | --- |
| `docs/index.html`, `style.css`, `app.js` | Nine hash routes, historical inventory, navigation and connection study. |
| `docs/atlas.js`, `base-kits.json`, `talent-atlas.json`, `talent-groups.json` | Three hero kits, 78-talent comparison and explicit grouping rules. |
| `docs/tiers.js`, `focus.js` | Carmilla tier placement, local storage, undo/reset, red focus names. |
| `docs/context.js`, `context.css`, `rework-context.json` | Current release, direction and community ideas. |
| `docs/builds.js`, `build-baseline.json` | Three pictured builds, 30 slots, 19 unique icons, author ratings. |
| `docs/research.json`, `evidence/` | Historical research and preserved source/visual evidence. |
| `context/` | Consolidated handoff, selected original quotes, decisions and archive. |

There is no framework/build system or server API. Asset and fetch URLs are
relative for `/carmilla/`. Fonts/icons are bundled locally. The public site has
no account system; tier assignments are browser-local under
`carmilla-tier-list-v1`. Origin changes separate localhost and public rankings.

## Next-release candidate: resources + MP exception

[0.4.12 candidate](../docs/releases/0.4.12-candidate.md), source **05df10bb** on
`codex/carmilla-0.4.12`. `revise_0412.py` and `resource_rework.py` patch the pinned
revised 0.4.11 archive. The earlier sections describe the 0.4.11 baseline.

Onslaught’s `Skill Attack Special Rush Timer.duration` changes from 3 to 6.
The armed flag, DASH consumption, SPECIAL rearming, damage and UI references are
unchanged. Relative to the previous resource package, the only gameplay-object
change is this timer; all 13 tooltip banks now say 6 seconds. Jinn Charge’s actual
arming duration has not been established and was not used as a verified value.

Puncture owns a self-only `ENEMY_KILLED` listener. Its event enables a routing
state, invokes native `Event Blood Gain`, then explicitly clears routing. A new
first selector branch supplies 7/10/13/16; native storage, cap and UI remain.
Four hero and two orb damage debuffs no longer apply the death-explosion marker.
Their BLEED entries remain unchanged. The old generic Ignite damage override
is detached. No nearby-death reward or BLEED filter was added.

Reserve’s controller owns a new full-BLOOD/normal-form tester instead of the old
capacity state. It starts a persistent 20/17/14/11-second cooldown and sends
`CLEAR_TRAIT_CD` to self with true payload. UI references the cooldown duration
and timer elapsed accessor. The timer continues through form changes and cleans
up on ownership loss. Update6 Life Tap’s slot cooldown is disabled and its own
ten-second timer remains unchanged. No remaining-TRAIT-cooldown predicate is
available here: already-ready TRAIT can consume Reserve’s proc.

MP’s modifier predicate remains Cruel armed AND MP’s active-combo event OFF.
The combo-start selector, native MP damage curve, hit budget and effects remain.
The optional `--boiling` paid-Life-Tap gate is excluded from the default package.

43 focused regression cases pass, including serialized predicates, all rarity
curves, exact object/member allowlists, routing teardown, unchanged native gain
subtrees, removed explosion conditions, Life Tap controller isolation, round-trip,
entity checks, tooltip coverage, reproducibility and output/input protection.
Lint: 0 errors, 1 inherited private-material warning. No SDK/loader/save/game
installation changes. Tests do not execute engine event scheduling or prove
kill attribution. Those belong in the [live checklist](open-questions.md).
