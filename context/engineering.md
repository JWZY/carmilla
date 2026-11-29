# Engineering handoff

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

## Next-release candidate: MP damage exception

The latest implementation is [0.4.12 candidate](../docs/releases/0.4.12-candidate.md),
source commit `d1479b54`, branch `codex/carmilla-0.4.12` in the SDK repository.
Use `revise_0412.py` against the **revised** 0.4.11 ZIP; default output includes
only the selected MP exception and its tooltips. Additive stacking is superseded.
Only Cruel Strike's owned damage-debuff condition on `Ultimate 2 Ability Damage`
changes. It reads `Cruel Strike Bonus Outside Mass Punishment` through the native
tester boolean accessor; the predicate is Cruel armed AND MP active-combo-zone
event OFF. The existing MP damage selector uses the same event. Do not edit the
combo-start selector or clone the shared damage component just for this exception.

The optional `--boiling` authoring path adds an owned, one-frame gate into the
existing regeneration proc from successful Life Tap payment, both base and Update6.
It is separately package-tested but is not in the default MP candidate. Blood
Reserve remains vanilla; its capacity decision and targeted cooldown reset are
still open. No SDK, loader, save or installed game files were changed.
