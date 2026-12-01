> **Latest direction, 30 November:** See [current-0.4.12.md](current-0.4.12.md). Reserve now gives +20/30/40/50% capacity and generation; its TRAIT reset and BR-READY-01 are superseded. Boiling regeneration replenishment and a new Life Tap POWER guard are implemented but untested. Boiling’s 20% BLEED remains unfinished. Puncture and Reserve still need live tests. Older dated entries below are history.

# Context index

**Site now has two pages:** Current rework and Design review. See the
[consolidation record](site-consolidation.md) for what was retired and preserved.

Captured 28 November; updated **30 November 2026, America/Toronto**.

Start with the [0.4.12 resource candidate](../docs/releases/0.4.12-candidate.md)
for what is implemented and untested. 0.4.12 is published as a prerelease for testing; 0.4.11 remains the stable baseline.

## First task for the next agent

Read [current-0.4.12.md](current-0.4.12.md). Retest Puncture and Reserve's new
capacity/generation behavior, the new Life Tap POWER guard and Boiling expiry
replenishment. Finish the BLEED exclusions/coverage investigation in the handoff. **Do not implement BR-READY-01:** its TRAIT-reset design
was explicitly replaced. The native-hooks candidate is local; the older finisher
build remains the public prerelease.

## Reusable design evaluation

The [rubric v1.1](../docs/design-rubric.md) now assesses the actual 0.4.12 resource
candidate at **B overall**, using the author’s latest explanation of BLEED,
damage and fuel as separate POWER requirements. Midgame rises C+ → B and kit
connections B+ → A−. These are projections; the new gameplay is untested.
[Previous assessment](../docs/design-rubric-before-resource-rework.md) and
[blank scorecard](../docs/rubric-scorecard.md). At the author’s request, v1.1 removes the usability criterion. The eight remaining
criteria, their grades and the overall B are unchanged. Read [open questions](open-questions.md) for live tests.

The [basic ATTACK reference](basic-attack-reference.md) records claw damage, BLOOD,
stagger and the five-hit chain, checked against the published archive.

## Reading order

| File | Purpose |
| --- | --- |
| [0.4.11-handoff.md](0.4.11-handoff.md) | The current release contract and proof boundaries. |
| [conversation-quotes.md](conversation-quotes.md) | Selected original words from this conversation and supplied community discussion. |
| [decisions.md](decisions.md) | Current, reverted and superseded choices in sequence. |
| [engineering.md](engineering.md) | Data paths, known wiring, validation, exact color parameters and reproducibility. |
| [open-questions.md](open-questions.md) | Unresolved behavior and design questions only. |
| [images.md](images.md) | Four original attachments and supporting visual evidence. |
| [release-handoff-published.md](release-handoff-published.md) | A saved copy of the amended public release text. |
| [deployment.md](deployment.md) | Hosting, local development, checks and rollback. |

## Records kept with the site

- [Current release and philosophy](../docs/rework-context.json): the eight current
  behavior/reversion entries, four goals, community discussion and sixteen ideas.
- [Current build baseline](../docs/build-baseline.md): nine talents plus one
  ultimate in each screenshot, author ratings and preferred starter/finish.
- [Full working context](../docs/context.md) and [resume notes](../docs/RESUME.md).
- [Earlier proposed reworks](../docs/recommendations.md): not selected changes.
- [Onslaught rendering](../docs/onslaught-visual.md), current/original color data
  and [0.4.11 archive checks](../docs/releases/0.4.11-checks.json).
- The 26 November [research inventory](../docs/research.json), comparison data,
  decoded component snapshots and historical review, retained for traceability.

## Which source wins?

1. Later explicit author decisions and confirmations establish current intent
   and reported playtest results.
2. The revised 0.4.11 archive and matching checks establish what was packaged.
3. Official card data establishes reference names, icons and published descriptions.
4. Supplied community observations and the author’s build scores establish design
   context; they are not controlled damage measurements.
5. Earlier proposals and historical package notes explain how the work evolved.
   They do not override a later reversion or confirmation.

The published 0.4.11 ZIP SHA-256 is
`386d67fc8df436c3446f1a12bb5f4ead72c77308e6d1645c2f8c461f5caf7b1e`.
The original 0.4.11 ZIP used for the revision has SHA-256
`9ac177ea80654192afe4eee048885a78a2eac8a223dc04b7f06765297e666c7e`.

## Scope of the archive

This is a detailed, curated handoff, not a claimed complete transcript export.
Original excerpts are quoted as supplied, with HTML entities decoded and layout
normalized. Source message dates are not assigned unless known; the capture date
above is not the date of every underlying community message or video.

[archive/](archive/) preserves earlier working files, including older uncommitted
historical notes that were present during export. They are explicitly superseded.
The exact source checkout and file hashes are in [provenance.json](../provenance.json).
