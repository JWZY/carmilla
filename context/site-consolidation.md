# Site consolidation — 30 November 2026

The author asked to remove talent comparison, Carmilla tiers and base kits, and
merge the remainder into one or two pages focused on actionable insights.

## Current structure

| Former page | Treatment |
| --- | --- |
| Talent comparison, Carmilla tiers, Base kits | Removed from the UI; original datasets remain historical references. |
| Carmilla details | Retired 26 November / 0.4.2 inspection. Current mechanics appear once in Current rework. |
| Release status | Current rework (#review): one combined candidate behavior table and verification status. |
| Current builds | Three concise build-path rows in Design review; original picks/screenshots stay in build-baseline.md and evidence/. |
| Rework direction, Build connections | Folded into build-path explanations and rubric. Repeated goals/loops/curve tables removed. |
| Design rubric | Design review (#design-rubric): same nine criteria and grades, concise assessments, optional standards and full downloads. |
| Community discussion | Actionable MP rationale retained as optional detail. Quotes and unselected ideas remain in the repository. |

This is a presentation change only. No gameplay, candidate ZIP, rubric grade,
standard, base-game rating or confirmation changed. Published gameplay remains
0.4.11. The 0.4.12 candidate still includes the 6-second Onslaught window and still
lacks BR-READY-01, the approved Reserve readiness guard.

## Preservation

- Original quotations: conversation-quotes.md (existing wording unchanged).
- Original images/provenance: images.md, images/, and docs/evidence/build-baseline/.
- Full rubric and blank scorecard: docs/design-rubric.md and docs/rubric-scorecard.md.
- Research datasets remain at their original paths; they are not runtime pages.
- Deleted page scripts/styles remain recoverable in Git before this consolidation.
- Browser key `carmilla-tier-list-v1` remains untouched. Removing the board does
  not erase or migrate saved rankings.
- Old hashes map to the appropriate surviving page; earlier Working read,
  Sources/session notes and Onslaught study pages stay retired.

Avoid regrowing separate pages for every working-session artifact. Add a new
finding to the current behavior, rubric or next-decision section; put evidence
and historical reasoning in the repository archive.

## Follow-up: rubric criterion removed

At the author’s request, rubric v1.1 removes “Make intended sequences usable and
legible” from the source, site, full assessment and blank scorecard. Eight criteria
remain. Their grades and the overall B are unchanged. The earlier nine-criterion
assessment remains in Git history; release-status checks are still tracked.

## Strongest recommendation — 30 November 2026

The author requested a recommendation at the end of Design review. Its source
is `docs/design-rubric.json.recommendation`; the exporter keeps the final page
section and full Markdown download aligned. Prioritize low-investment late
POWER after completing and testing this batch. This is advice, not approval of
another gameplay mechanic. No grades changed and no new page was added.
