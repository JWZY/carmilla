# Carmilla design rubric v1.0

0.4.12 resource candidate · Puncture + Blood Reserve + MP exception + 6s Onslaught

Implemented and package-checked · new gameplay untested

**Overall: B.** A stronger midgame plan. Test the resource loop before adding more.

Puncture now addresses POWER’s fuel requirement directly. Alongside Blood Rage’s completed-quest BLEED, existing damage talents and broader form access, this reduces the ingredients a functional POWER build needs. SPECIAL gains optional area damage from Onslaught, while the MP exception lowers the dominant finish.

This is a credible place to stop adding mechanics and playtest. The projected midgame and build-choice scores improve, but the overall completion grade remains B: kill-driven fuel does not yet establish a dependable job for lightly invested POWER late game, and the new resource loop is untested.

## Assessment scope

- Assesses the built 0.4.12 resource candidate, SHA-256 2fd9fc77193c9e393a3b68e576739952a13690d871327cbcb60599184f6d511e. Public gameplay release remains 0.4.11.
- Puncture grants 7/10/13/16 BLOOD per kill, without requiring BLEED, replacing death explosions. Kill attribution, simultaneous kills and actual resource payoff still need in-game checks.
- Blood Reserve replaces maximum-BLOOD capacity with a full-BLOOD, normal-form TRAIT reset every 20/17/14/11 seconds. Its proc can be spent while TRAIT is already ready; the older useful-reset-only assumption was not implemented. Life Tap’s separate timer is unchanged in the data.
- Mass Punishment excludes Cruel Strike’s damage bonus while retaining its vanilla finisher shortcut. Other revised 0.4.11 behavior is inherited.
- Blood Rage’s BLEED reward begins after quest completion, not immediately when the starter is selected at level 1. Life Tap and Blood Rage are alternative starters; the optional Life Tap → Boiling Blood addition is excluded.
- Grades are expected design outcomes, not new playtest results, satisfaction percentages or changes to the author’s base-game 10 / 8 / 4 build ratings. The fixed rubric v1 standards are unchanged.
- BR-READY-01 is now approved: preserve Reserve while transformation TRAIT is already ready. Implementation is unfinished pending native game data. This annotation changes no package behavior, grades or evidence confidence.
- Onslaught now arms for six seconds after SPECIAL, up from three. Only timing and tooltip wording change. This adds positioning flexibility; live results are pending and grades remain unchanged.

## Reusable grading scale

- **A: Goal substantially met.** The intended benefit is dependable across representative builds and encounters; remaining gaps are minor.
- **B: Meaningful progress.** The change directly helps, but important conditions or coverage gaps remain.
- **C: Partial or conditional.** There is a useful interaction, but the original problem still commonly survives.
- **D: Little progress or a poor trade.** The target problem is largely untouched, or the change shifts it somewhere equally troublesome.
- **F: Works against the goal.** The change materially worsens the target problem or violates a deliberate character limitation.

Overall B remains an editorial judgment under rubric v1’s core-goal cap, not an average. Relative to the previous snapshot, midgame rises C+ → B, build choice B− → B and connections B+ → A−. POWER rises C → C+ but stays the main incomplete core outcome; usability falls B → B− because Reserve can spend an unhelpful reset.

## Grading rules

1. Grade the resulting player experience, not the number of talents changed. A small change can earn an A; a large rework can earn a C.
2. Use + or − only to locate a result near the next band. Keep evidence confidence separate: a promising design is not a confirmed outcome.
3. For POWER across the run, grade the weakest important phase. Strong early damage cannot cancel out a late-game ability with no useful job.
4. Judge ordinary drafts as well as ideal combinations. Show gains with and without the enabling talent, with Bat Master and alternative starters, and against packs and bosses.
5. Keep outcome categories separate: midgame asks about levels 6–9; late game asks about level 10+ dominance; breadth asks how many choices remain viable; connections asks how actions feed one another.
6. Do not add every reworked talent to one imaginary build. Track which picks, starter and ultimate are required for each benefit.
7. A C-range core outcome caps the overall completion judgment at B; a D-range core outcome caps it at C. A D or F in deliberate limitations means the rework is not ready to be called complete.
8. Call the original goals substantially met only when all four core outcomes and deliberate limitations are at least B, supported by representative playtests. This is a design-completion rule, not a ban on releasing a useful iteration.
9. Keep rubric v1 criteria fixed across iterations. Save each assessed package, assumptions, grades and evidence as a separate snapshot; change rubric version if the standards change.

## Current grades

| Criterion | Grade | Group |
| --- | --- | --- |
| POWER is useful throughout the run | C+ | Core outcomes |
| Ease the weaker midgame paths | B | Core outcomes |
| Tame the late spike without hollowing out the finish | B+ | Core outcomes |
| Improve talent and build choice | B | Core outcomes |
| Make the kit’s actions feed one another | A- | Supporting qualities |
| Keep Carmilla’s identity | A | Supporting qualities |
| Preserve meaningful costs and weaknesses | B | Supporting qualities |
| Make intended sequences usable and legible | B- | Supporting qualities |
| Use the fewest changes that solve the problem | A- | Supporting qualities |

### POWER is useful throughout the run — C+

**An A:** POWER has a worthwhile role early, mid and late, including in a Bat Master run with little POWER investment. Its value can be damage, setup or utility; it need not be the best button everywhere.

Blood Rage supplies a BLEED enabler after quest completion: channel POWER for its own payoff, or tap POWER to set up SPECIAL. Puncture provides fuel from kills, reducing reliance on extra SPECIAL charges/cooldown or Raven’s Effigy. Furious Tempest and Flesh Rip still supply damage investment.

**Remaining gap:** This improves a supported POWER build more clearly than an uninvested late-game cast. Puncture must earn kills before refueling; an isolated boss supplies little fuel. Easier resource costs alone do not make POWER worth its cast time.

**Next evidence:** At early game, levels 6–9 and level 10+, compare packs and bosses with zero or one POWER-support pick, then a dedicated POWER build. Record why casting POWER beats the next available action, not just its total damage.

To reach B, establish a repeatable low-investment late-game POWER use without Blood Rage, alongside a functional dedicated build against both packs and bosses.

Projection · moderate confidence

### Ease the weaker midgame paths — B

**An A:** Typical levels 6–9 runs feel functional without the MP finish or a specific ideal talent chain, while the already-safe DEFENSE route does not receive most of the improvement.

The package now addresses BLEED access, damage investment and BLOOD fuel as distinct needs. Puncture offers a generation pick independent of SPECIAL investment; Reserve can turn a full bar into earlier Winged Form access. Onslaught rounds out SPECIAL’s area damage and Seductive supplies shared status/stagger.

**Remaining gap:** This is a stronger route through levels 6–9, not proof that every draft improves. Low kill rates, missing Puncture, an unfinished Blood Rage quest or an already-ready TRAIT reduce the gain. The strong DEFENSE route also benefits.

**Next evidence:** Compare ordinary POWER and SPECIAL drafts at levels 6–9 with and without Puncture, then with Reserve. Record the minimum support needed, kill-driven BLOOD gained, forced refill actions, health paid and clear time; separate packs from bosses.

To reach A, show smoother ordinary drafts before level 10 without merely raising the already-safe route or requiring a new mandatory Puncture + Reserve pair.

Projection · lower confidence

### Tame the late spike without hollowing out the finish — B+

**An A:** Cruel Strike + MP stays satisfying but no longer dictates the ultimate choice across unrelated builds. Standalone Cruel Strike and non-MP endings remain functional.

The MP-only damage exception directly targets the multiplication while preserving the shortcut and ordinary Cruel Strike. Winged Form Impalement already has a resource-cost improvement; alternatives have not been left wholly untouched.

**Remaining gap:** The rapid, mobile, wide-area finisher loop still exists. Removing its multiplier does not prove it has stopped dominating, or that the reduction is correctly sized.

**Next evidence:** At comparable level-10+ stats and elapsed time, compare MP alone, Cruel alone, both together and Impalement endings. Record per-hit damage, hit frequency, area coverage, safety and actual clear time.

To reach A, confirm the combined finish remains enjoyable while competing endings are sensible choices. Do not compensate every ultimate merely to preserve the old peak.

Projection · moderate confidence

### Improve talent and build choice — B

**An A:** Several starters and ultimate endings are credible, and more talents are useful in ordinary drafts without becoming universal mandatory picks.

Puncture offers a resource option where POWER previously leaned on SPECIAL charges, SPECIAL cooldown or Raven’s Effigy. Reserve can support any route that generates BLOOD and values transformation. Blood Rage and Onslaught give more distinct reasons to choose their paths; the MP exception makes other endings relatively more attractive.

**Remaining gap:** Bat Master’s whole-run utility remains a high opportunity cost. Heartbreak, Mistress of Pain and Boiling Blood remain near vanilla. Watch whether Puncture becomes mandatory rather than an alternative.

**Next evidence:** Record actual offered talent choices, what was taken and what was rejected. Compare whole-run value across starters and endings, including runs without MP; do not count theoretical links as evidence of desirable picks.

To reach A, show credible alternatives at starter, ordinary-talent and ultimate decisions without replacing the old mandatory package with a new one.

Projection · lower confidence

### Make the kit’s actions feed one another — A-

**An A:** Ordinary actions create useful opportunities for several other abilities, with clear conditions and no compulsory multi-talent chain.

Kills feed BLOOD through Puncture; full BLOOD feeds form access through Reserve; form access supports the next ability sequence. Completed Blood Rage lets POWER enable BLEED payoffs for POWER or SPECIAL, and Onslaught lets SPECIAL feed a DASH rush. These are useful shared actions without flat universal damage bonuses.

**Remaining gap:** These are alternative, overlapping paths, not one build that owns every ingredient. Kill attribution, actual reset value and self-sustaining loops are untested; Blood Rage and Life Tap cannot normally coexist.

**Next evidence:** Record what the player does differently because of each connection. Count useful Reserve resets and seconds of waiting removed, plus how often an available proc has no practical value.

To reach A, establish several useful sequences across real builds rather than relying on one prescribed rotation.

Projection · moderate confidence

### Keep Carmilla’s identity — A

**An A:** BLEED, health/BLOOD tradeoffs, predatory mobility and transformation explain the rewards. New mechanics feel like parts of Carmilla rather than unrelated generic stats.

Kills replenishing BLOOD, stored BLOOD earning form access, POWER applying BLEED and SPECIAL flowing into a rush fit Carmilla’s predatory resource economy. No extra currency, general damage multiplier or unrelated speed reward is needed.

**Remaining gap:** Thematic fit does not establish balance or require every talent to use BLEED.

**Next evidence:** Explain each mechanic in one sentence through an existing Carmilla action or resource. Check that the rule, tooltip and observed behavior tell the same story.

Maintain this grade by avoiding extra currencies or unrelated bonuses merely to patch damage gaps.

Design fit · high confidence

### Preserve meaningful costs and weaknesses — B

**An A:** Health/BLOOD and exposure remain meaningful, reduced night healing matters, and the kit does not acquire general armor/shields or an effortless self-funding form loop.

Health costs, reduced night healing and the lack of base armor/shields remain. Reserve replaces capacity and requires full BLOOD, normal form and an internal cooldown. Puncture rewards kills rather than granting fuel continuously.

**Remaining gap:** Kill-driven refueling plus repeated form access could make dense packs nearly self-funding, especially on the already-strong route. Conversely, an isolated boss can retain the resource bottleneck. Both extremes need testing.

**Next evidence:** Measure BLOOD gained per kill, overflow, health paid, form uptime and downtime by rarity, day/night and encounter density. Include fast-refill SPECIAL and the leading DEFENSE route, not only POWER.

To reach A, show that access is smoother while players still make consequential spending and exposure decisions.

Projection · lower confidence

### Make intended sequences usable and legible — B-

**An A:** Inputs, proc windows and cooldown feedback reliably support the intended actions without accidental interruption, wasted resets or misleading cards.

Puncture has a simple, BLEED-independent rule. Life Tap’s animation removal and Onslaught’s six-second DASH window/indicator reduce friction; the vanilla finisher shortcut remains. Reserve has native cooldown feedback wired into its card.

**Remaining gap:** Reserve currently starts its internal cooldown even when TRAIT was already ready; the prior useful-reset-only assumption does not hold. Live reset timing/feedback, kill credit and same-orb Life Tap continuity remain unconfirmed. Seductive remains awkward by the author’s account. The readiness guard is approved but unfinished (BR-READY-01); its benefit is not included in this grade.

**Next evidence:** Verify the new resource/MP mechanics and six-second Onslaught timing in game. For Reserve, record useful versus wasted procs, already-full cases and timer progress across form changes; confirm Life Tap’s separate cooldown remains. Test multiple simultaneous kills and own/teammate kill credit for Puncture.

To reach A, verify the intended sequences and their edge cases in game, with understandable feedback.

Mixed evidence · lower confidence

### Use the fewest changes that solve the problem — A-

**An A:** Each change addresses an identified problem with understandable rules, minimal special cases and no unnecessary replacement of functioning mechanics.

The MP correction removes one outlier interaction while preserving its shortcut. Puncture replaces a more complicated death-explosion system with a familiar BLOOD reward. Reserve adds a resource/form connection; Seductive stays put after a meaningful improvement.

**Remaining gap:** There are still kill-attribution and cooldown edge cases to resolve. The fewest changes are successful only if they remove the actual bottlenecks; avoid adding more red-talent mechanics before observing this batch.

**Next evidence:** For every rule, name the problem it solves and the affected play sequence. Reconsider any rule whose added complexity does not produce observable value.

Maintain this grade by evaluating the current batch before adding compensating mechanics to every remaining red talent.

Design scope · moderate confidence

## Blood Reserve’s contribution

Any ability earns kills → Puncture grants BLOOD → ATTACK / SPECIAL also build BLOOD → Full BLOOD in normal form → Reserve attempts TRAIT reset → Winged Form supports the next ability sequence

Puncture and Reserve solve different problems: generation and access. Puncture can fund POWER through kills without extra SPECIAL investment; Reserve can turn that fuel into transformation access. Both also help SPECIAL and DEFENSE, so measure which route benefits most.

Reserve checks full BLOOD, normal form and its own ready internal cooldown. It does not check whether TRAIT has remaining cooldown, so a full bar can spend the proc without saving time. The 20/17/14/11-second limit is maximum frequency, not guaranteed uptime.

Illustration: full BLOOD with 8 seconds left on TRAIT can save 8 seconds. Full BLOOD with TRAIT already ready saves none and still starts Reserve’s cooldown. At Common Puncture, three credited kills grant 21 BLOOD before the normal capacity cap; these are arithmetic examples, not measured game results.

Kills can arrive too late to help a struggling channel, while strong pack clear can snowball. Reserve can also reward fast-refill SPECIAL or the already-safe DEFENSE route more than an incomplete POWER draft.

Puncture still supplies fuel without Reserve; Reserve still works with ordinary ATTACK/SPECIAL generation without Puncture. Neither needs Blood Rage to function. The package should offer substitutes for missing support rather than demand that every new talent be selected.

## Expected run curve

- **Early game:** Keep the existing strong foundation. Blood Rage offers a BLEED path once its quest is completed; later talent picks add resource options. Do not describe the BLEED reward as immediate at level 1 or let kill refueling unnecessarily escalate an already-strong opening.
- **Levels 6–9:** Puncture can replace some SPECIAL-based refill investment; Reserve can shorten waits for form. SPECIAL gains optional area damage from Onslaught. Separate typical pack clearing from weak drafts and isolated bosses. Count required support picks and wasted Reserve procs.
- **Level 10+:** Lower the MP multiplication peak while preserving the shortcut; retain Winged Form Impalement’s cost improvement and shared fuel/access options. Low-investment POWER still needs a worthwhile role. Removing one multiplier does not prove the mobile MP finisher has stopped dominating.

## What to evaluate next

1. Finish approved BR-READY-01 once native TRAIT readiness data is available: prevent both the reset and Reserve cooldown from starting while TRAIT is ready. Then verify it in game before reassessing usability.
2. Test Puncture and Reserve behavior first: each rarity, multiple kills, own versus teammate credit, normal/winged form, internal cooldown, already-ready TRAIT and Life Tap timer isolation.
3. At levels 6–9, compare POWER with one generation solution: Puncture versus a SPECIAL charge/cooldown option, then add Reserve separately. Include incomplete drafts, packs and isolated bosses; count forced refill actions and health costs.
4. With Bat Master and little POWER investment, repeat a late encounter and record whether POWER earns its cast time. Compare with completed Blood Rage setup; do not confuse dedicated-build improvement with the low-investment goal.
5. Compare MP with and without Cruel at equal stats and verify the shortcut remains. Compare other endings for clear time, safety and satisfaction, not only isolated damage.
6. Record package hash, starter, talents/rarities, level, day/night, difficulty, items/stats, solo/team context, encounter and observed result. Reuse these nine criteria; no new mechanics are needed to begin this evaluation.

## Source context

- [Author goals, decisions and original quotes](https://github.com/JWZY/carmilla/blob/main/context/conversation-quotes.md)
- [Recorded base-game build baseline](build-baseline.md)
- [Actual 0.4.12 candidate scope](releases/0.4.12-candidate.md)
- [Earlier assessment and superseded additive proposal](power-curve-assessment.md)
- [Earlier rubric snapshot · before the resource rework](design-rubric-before-resource-rework.md)
- [Approved but unfinished Reserve readiness guard · BR-READY-01](https://github.com/JWZY/RavenswatchModManager/blob/05df10bb5504d96a13795f7e3c382fcd0afcf89f/tools/carmilla_rework/TRAIT_READINESS_HANDOFF.md)
