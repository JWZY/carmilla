# Hosting and maintenance

Target: **https://javanwang.com/carmilla/**
Repository: **https://github.com/JWZY/carmilla**

## Hosting shape

GitHub Pages publishes `main` → `/docs` from this public repository. It is a project
site beneath the existing `JWZY/jwzy.github.io` user site. That user site already
owns `javanwang.com`; the project inherits the domain. Do **not** add a project
`CNAME` for the root domain or modify the personal homepage/DNS to deploy this site.

This follows GitHub's [custom-domain inheritance documentation](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/about-custom-domains-and-github-pages).
Only `docs/` is deployed as the website. Context and images outside it remain
available through the public GitHub repository. There are no mod binaries, SDK,
loader, server application, database, secrets, account system or payments here.

## Local workflow

From the repository root:

```sh
python3 scripts/check_site.py
python3 -m http.server 8765 --bind 127.0.0.1 --directory docs
```

Open `http://127.0.0.1:8765/`. For a project-path smoke test, serve a temporary
parent directory containing a `carmilla` link to `docs/` and visit `/carmilla/`.
Keep all image/font/script/fetch references relative. `docs/.nojekyll` prevents
unnecessary Jekyll processing; no install or bundle step is required.

Before pushing, inspect local changes for unrelated files and run the checker
plus a browser smoke test at desktop/mobile widths. Verify both current routes,
legacy redirects, release text and rubric disclosures. Never clear browser storage
to validate rendering; the retired tier placements must remain untouched.

## Release workflow

Commit site/context edits and push `main`; GitHub Pages rebuilds from `/docs`.
Check Pages build status and then fetch the live page and its assets. Deployment
success alone is not a substitute for opening the public path. Keep the latest
site-publication evidence in `deployment-checks.json` alongside this document.

The original mod release remains in RavenswatchModManager. Updating the workbench
does not authorize replacing its ZIP, changing gameplay values or bumping versions.

## Rollback

Revert the faulty site commit on `main` and push so Pages redeploys the previous
state. Verify the public route and assets after redeploy. If this first deployment
must be withdrawn, disable Pages for **JWZY/carmilla** only; do not change the
personal user site's Pages or DNS settings. Browser-local tier assignments remain
on the same origin and storage key across normal site deploys.

## Publication check record

Local validation passed at 1440×1000 and 390×844 under `/carmilla/`, including
all nine routes, linked tier placement/undo, image disclosures, fonts and local
references. [Desktop screenshot](evidence/site-desktop.png) ·
[Mobile screenshot](evidence/site-mobile.png). Live deployment results are recorded
in [deployment-checks.json](deployment-checks.json).

The first deployment passed on 28 November 2026 (America/Toronto): nine routes
worked at both widths, all 45 checked site assets matched local hashes, and
HTTP/missing-trailing-slash requests resolved to the HTTPS project URL. The
personal homepage's content hash remained unchanged. The published content
commit and Pages build result are recorded in the check file.

## Rubric page update — 29 November 2026

The added `#design-rubric` route brings the workbench to ten pages. The fixed
rubric and proposed-package snapshot live in `docs/design-rubric.json`; render
with `python3 scripts/export_rubric.py`, then check with `--check` plus the site
checker. The new page and expandable evidence were inspected in native Chrome
at desktop size and a 390×844 responsive viewport. No browser rankings were changed.


## Reserve readiness handoff — 30 November 2026

BR-READY-01 is explicitly marked approved but unfinished in the release status,
current rubric and repository context. Gameplay, package hashes, grades and tier
storage are unchanged. The exporter/package suite passed 61 cases; site, rubric
export, JavaScript syntax and diff checks passed. The local desktop release-status
notice and handoff link rendered correctly. A fresh mobile check could not be
completed: native browser focus changed during inspection, then accessibility
inspection timed out; browser-tab control was unavailable. Do not treat the earlier
mobile checks as validation of this copy update. See `readinessHandoffUpdate` in
[deployment-checks.json](deployment-checks.json) for publication evidence.


## Six-second Onslaught revision — 30 November 2026

The 0.4.12 candidate now records a six-second Onslaught window; published 0.4.11
retains its historical three-second rule. Local release-status text was inspected
in native Chrome at desktop size and at 390×844. The added Onslaught row wraps
correctly in the stacked mobile table, and the unfinished Reserve notice remains
visible. Desktop view was restored afterward. No rankings were changed.
Package tests: 43 passed; site references, rubric exports, JavaScript syntax and
diff checks passed. See `onslaughtWindowUpdate` in
[deployment-checks.json](deployment-checks.json) for publication evidence.

## Two-page site — 30 November 2026

The landing page is Current rework (#review); Design review (#design-rubric) is
the only other page. Run the rubric exporter before validation. The site is now
statically readable and only loads app.js for navigation. Verify both pages,
legacy hash redirects, disclosures and narrow layouts before publishing. Original
research files and images remain available without their former UI routes.

## 30 November — capacity/generation update

The site now reflects the local 0.4.12 candidate from implementation commit
`0dc284fe`, including vanilla Cruel Strike text, Reserve capacity/generation,
and explicit Boiling/Life Tap blockers. The publicly downloadable mod remains
the older finisher build; this site update does not replace that release asset.

Static link/data checks and rubric export checks passed. Desktop/mobile visual
checks were attempted but could not run: browser access is unavailable to this
chat. No screenshot or visual-validation claim is made for this content update.

## 30 November — native-hook repair update

Published status now follows implementation commit `41f07c7f`: Life Tap
POWER guard and Boiling regeneration replenishment/paid trigger implemented but
untested; 20% BLEED still unfinished. The local candidate checksum is recorded
in the current release document. The public mod prerelease is unchanged.

Both site routes and an expanded rubric disclosure were inspected in native
Chrome at desktop size and a 390×844 responsive viewport. The only console
error observed was the local server’s missing root favicon. Site references and
rubric exports pass; grades remain unchanged. Browser storage was not changed.

Pages built successfully from `6e41391`; all seven checked live documents,
including the page, rubric, candidate notes, checks and tooltips, match local
bytes exactly. Hashes are saved in deployment-checks.json.

## 1 December — Boiling scope correction

Removed Life Tap → Boiling Blood and deferred Boiling BLEED. Current page,
rubric recommendations, descriptions and handoffs now retain regeneration
replenishment only. Version stays 0.4.12; the new test ZIP is local only.

Static site and rubric checks pass. A new visual check was deferred because
the user was actively changing Chrome during the preview attempt; no new
desktop/mobile check is claimed. The layout is unchanged.
