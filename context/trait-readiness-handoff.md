# BR-READY-01 — approved, unfinished

Recorded 30 November 2026. **Blood Reserve must preserve its proc while
transformation TRAIT is already ready.** The author approved this behavior and
asked to hand implementation to an agent with access to native game files.
No further design decision is needed.

The existing 0.4.12 candidate still lacks this guard. It can spend its
20/17/14/11-second internal cooldown on an already-ready TRAIT. The original readiness
handoff changed no gameplay. A later approved revision extends Onslaught from
3 to 6 seconds; preserve that change while implementing this guard. The published baseline stays 0.4.11.

Start with the [detailed implementation handoff](https://github.com/JWZY/RavenswatchModManager/blob/05df10bb5504d96a13795f7e3c382fcd0afcf89f/tools/carmilla_rework/TRAIT_READINESS_HANDOFF.md) in
`JWZY/RavenswatchModManager`, branch `codex/carmilla-0.4.12`, current package source
`05df10bb`.

It includes:

- The exact `patch_reserve()` edit point, annotated `UNFINISHED BR-READY-01`.
- The missing native cooldown/readiness evidence and controller/UI leads.
- A read-only exporter with `--ability-ui` to collect common and Carmilla life bars.
- Acceptance cases covering ready/on-cooldown TRAIT, full BLOOD, normal form,
  ownership, internal cooldown, extra charges and Life Tap's separate timer.
- The package hashes, rebuild instructions and documentation follow-up.

Gate entry into the Reserve cooldown state so **neither the reset nor Reserve's
cooldown starts while TRAIT is ready**. Do not substitute `R.ability.ready()`
(which only reports SDK dispatch discovery), an input lock or a guessed timer.

Exporter and existing package tests passed locally; no in-game test was possible.
[Original request and deferral](conversation-quotes.md#30-november--reserve-readiness-guard-approved-but-unfinished).
[Current candidate](../docs/releases/0.4.12-candidate.md).
The rubric remains B overall and B− for usability; an unfinished fix earns no
higher grade.
