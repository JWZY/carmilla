> **Latest direction, 30 November:** See [current-0.4.12.md](current-0.4.12.md). Reserve now gives +20/30/40/50% capacity and generation; its TRAIT reset and BR-READY-01 are superseded. Boiling regeneration replenishment and a new Life Tap POWER guard are implemented but untested. Boiling’s 20% BLEED remains unfinished. Puncture and Reserve still need live tests. Older dated entries below are history.

# BR-READY-01 — approved, unfinished

Recorded 30 November 2026. **Blood Reserve must preserve its proc while
transformation TRAIT is already ready.** The author approved this behavior and
asked to hand implementation to an agent with access to native game files.
No further design decision is needed.

The existing 0.4.12 candidate still lacks this guard. It can spend its
20/17/14/11-second internal cooldown on an already-ready TRAIT. The original readiness
handoff changed no gameplay. A later approved revision extends Onslaught from
3 to 6 seconds and another adds 25% to claw finisher damage/BLOOD/stagger.
Preserve both changes. 0.4.12 is a prerelease; stable baseline stays 0.4.11.

Start with the [detailed implementation handoff](https://github.com/JWZY/RavenswatchModManager/blob/96ed7576266c2beaef12420d147c27f921f44296/tools/carmilla_rework/TRAIT_READINESS_HANDOFF.md) in
`JWZY/RavenswatchModManager`, branch `codex/carmilla-0.4.12`, current package source
`96ed7576`.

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
The rubric remains B overall. Usability was removed as a grading criterion;
this unfinished implementation task still needs completion.
