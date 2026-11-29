# Carmilla rework workbench

**Live site: [javanwang.com/carmilla](https://javanwang.com/carmilla/)**

A standalone site and working-context archive for Arch / Javan’s Carmilla rework
for Ravenswatch. The current release baseline is **0.4.11**, including the
28 November 2026 Crimson / vanilla Blood Reserve revision.

This repository contains the **site and project knowledge**. The mod package,
SDK and implementation remain in
[JWZY/RavenswatchModManager](https://github.com/JWZY/RavenswatchModManager).

## Start here

Latest: [29 November power-curve assessment](docs/power-curve-assessment.md) —
Seductive held steady; three proposed changes assessed before implementation.

1. [Current 0.4.11 handoff](context/0.4.11-handoff.md) — shipped behavior, confirmations and remaining checks.
2. [Original conversation excerpts](context/conversation-quotes.md) — the author’s instructions, supplied community quotes and later corrections.
3. [Build baseline](docs/build-baseline.md) — pictured talents, the author’s 10 / 8 / 4 ratings and current preferred choices.
4. [Decisions and evolution](context/decisions.md) — what was selected, reverted, superseded or left as a proposal.
5. [Engineering handoff](context/engineering.md) — file/component map, exact Crimson values, package hashes and reproducibility boundaries.
6. [Images and provenance](context/images.md) — the four available original attachments, source crops and official icon references.
7. [Open questions and next session](context/open-questions.md) — what still needs an answer, without reopening confirmed work.
8. [Published release handoff](context/release-handoff-published.md) — saved release text, retained separately from this consolidated context.

The [context index](context/README.md) explains how these records relate to one another.

## Site contents

- All 78 talents across Carmilla, Scarlet and Aladdin, grouped by ability.
- Base-kit comparison for all three heroes.
- Carmilla’s S/A/B/C/D talent matrix and red rework priorities.
- Three concrete Carmilla build paths and matched icon strips.
- Current mod release, design goals, community discussion and earlier proposals.

Tier placements are saved in each browser’s local storage; they are not shared
or uploaded to GitHub. Rankings previously saved on localhost do not automatically
transfer to the public origin. The website does not modify game files.

## Develop and publish

The site is plain HTML, CSS, JavaScript and local JSON. No install or build step:

```sh
python3 -m http.server 8765 --bind 127.0.0.1 --directory docs
```

Open [localhost:8765](http://127.0.0.1:8765/). Validate local references and data with:

```sh
python3 scripts/check_site.py
```

GitHub Pages publishes **`main` → `/docs`**. Pushing `main` updates the site.
The custom domain is inherited from `JWZY/jwzy.github.io`; this project must
**not** add a `CNAME` for `javanwang.com`. See [deployment notes](context/deployment.md).

## Evidence boundaries

The author’s player reports, official talent identities, decoded asset findings
and design proposals are labeled separately. The 10 / 8 / 4 build scores describe
the author’s base-game assessment, not measured DPS or the balance of the modded
builds. Current decisions take precedence over historical notes.

Original user-supplied screenshots and selected quotes are preserved with their
available attribution. Missing video URLs, dates and patch numbers are not invented.
[Provenance](provenance.json) pins the imported workbench to its source commit.
[Credits](CREDITS.md) cover the game artwork and bundled fonts.
