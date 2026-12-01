# Carmilla design rubric v1.1

0.4.12 local candidate · native-hook repairs

Local 0.4.12 candidate; package-checked; new gameplay untested. Published prerelease is the earlier finisher build.

**Overall: B.** A stronger midgame plan. Test the resource loop before adding more.

Capacity plus proportional generation directly supports sustained BLOOD spending across builds. Puncture aims to reduce refill dependencies, Blood Rage supplies completed-quest BLEED, Onslaught rounds out SPECIAL and the MP exception targets the dominant finish.

Stop adding mechanics long enough to validate the implemented fuel changes. Low-investment late POWER remains incomplete; neither an untested repair nor an unfinished Boiling effect counts as a solved goal.

## Assessment scope

- Local candidate SHA-256 093ef6a8d169853ae6447f05760a260c1a0050aabc99a382df7042e88eb5b389; published prerelease remains the earlier finisher build.
- Maximum BLOOD and BLOOD generation increased by 20/30/40/50%. Native capacity behavior is retained; the TRAIT-reset rework is removed.
- Previous build granted zero BLOOD at every rarity in the author’s test. Integer-selector/event-routing repair is included; live retest pending.
- Regeneration replenishes after expiry during continued qualifying health sacrifice; paid Life Tap also triggers it. Implemented, untested. The 20% total direct-hit BLEED over five seconds during ANY active REGENERATION remains unfinished.
- Added a Kintaro-style POWER interruption guard for Life Tap; live retest required. Normal transformation and other action inputs are preserved. Other active abilities remain outside this repair.
- The MP-only damage exception, six-second Onslaught window and +25% normal claw finisher remain. Cruel Strike and MP descriptions are vanilla.
- Grades remain conditional design projections, not validated outcomes. Unfinished Boiling BLEED earns no credit; untested regeneration and Life Tap repairs do not raise grades. Original 10/8/4 build ratings and rubric standards are unchanged.
- Blood Rage BLEED begins after quest completion; Life Tap and Blood Rage are alternative starters.

## Reusable grading scale

- **A: Goal substantially met.** The intended benefit is dependable across representative builds and encounters; remaining gaps are minor.
- **B: Meaningful progress.** The change directly helps, but important conditions or coverage gaps remain.
- **C: Partial or conditional.** There is a useful interaction, but the original problem still commonly survives.
- **D: Little progress or a poor trade.** The target problem is largely untouched, or the change shifts it somewhere equally troublesome.
- **F: Works against the goal.** The change materially worsens the target problem or violates a deliberate character limitation.

Overall B and the existing row grades remain provisional projections. Reserve supplies fuel instead of bypassing TRAIT cooldown. Puncture, Life Tap and Boiling regeneration repairs need live tests; unfinished Boiling BLEED is excluded. No new playtest warrants higher grades.

## Grading rules

1. Grade the resulting player experience, not the number of talents changed. A small change can earn an A; a large rework can earn a C.
2. Use + or − only to locate a result near the next band. Keep evidence confidence separate: a promising design is not a confirmed outcome.
3. For POWER across the run, grade the weakest important phase. Strong early damage cannot cancel out a late-game ability with no useful job.
4. Judge ordinary drafts as well as ideal combinations. Show gains with and without the enabling talent, with Bat Master and alternative starters, and against packs and bosses.
5. Keep outcome categories separate: midgame asks about levels 6–9; late game asks about level 10+ dominance; breadth asks how many choices remain viable; connections asks how actions feed one another.
6. Do not add every reworked talent to one imaginary build. Track which picks, starter and ultimate are required for each benefit.
7. A C-range core outcome caps the overall completion judgment at B; a D-range core outcome caps it at C. A D or F in deliberate limitations means the rework is not ready to be called complete.
8. Call the original goals substantially met only when all four core outcomes and deliberate limitations are at least B, supported by representative playtests. This is a design-completion rule, not a ban on releasing a useful iteration.
9. Keep rubric v1.1 criteria fixed across iterations. Save each assessed package, assumptions, grades and evidence as a separate snapshot; change rubric version if the standards change.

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

Puncture offers kill fuel; Reserve increases pool size and all BLOOD gains together, so it supports longer spending sequences without a slower refill. Blood Rage addresses BLEED after its quest; Onslaught and Seductive support damage coverage and status.

**Remaining gap:** Puncture still needs a successful live retest. Reserve helps already-strong routes too and may not make a weak POWER cast worth its time. Isolated bosses still offer little kill fuel.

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

Reserve becomes a shared fuel option, including SPECIAL and regular attacks, without a TRAIT-reset condition. Puncture can reduce required SPECIAL refill investment if the repair works. Blood Rage and Onslaught provide distinct setup and damage options.

**Remaining gap:** Bat Master retains strong utility, several red talents remain near vanilla, and the best ending may still dominate. Boiling regeneration is partly implemented but untested; its alternative BLEED-enabler role is not shipped.

**Next evidence:** Record actual offered talent choices, what was taken and what was rejected. Compare whole-run value across starters and endings, including runs without MP; do not count theoretical links as evidence of desirable picks.

To reach A, show credible alternatives at starter, ordinary-talent and ultimate decisions without replacing the old mandatory package with a new one.

Projection · lower confidence

### Make the kit’s actions feed one another — A-

**An A:** Ordinary actions create useful opportunities for several other abilities, with clear conditions and no compulsory multi-talent chain.

Puncture feeds BLOOD; Reserve increases storage and generation for sustained ability spending. Completed Blood Rage lets POWER enable POWER or SPECIAL BLEED payoffs, and Onslaught lets SPECIAL feed DASH. The TRAIT-reset connection is retired.

**Remaining gap:** Puncture’s repaired gain is untested. More fuel can strengthen the existing top route as much as POWER. Paid Life Tap now connects to Boiling regeneration, but that path needs testing and the BLEED connection is unfinished.

**Next evidence:** Measure scaled BLOOD from each source, refills and the additional useful ability time purchased. Compare packs and bosses and builds with only one fuel talent.

To reach A, establish several useful sequences across real builds rather than relying on one prescribed rotation.

Projection · moderate confidence

### Keep Carmilla’s identity — A

**An A:** BLEED, health/BLOOD tradeoffs, predatory mobility and transformation explain the rewards. New mechanics feel like parts of Carmilla rather than unrelated generic stats.

More BLOOD storage and generation, kill-driven replenishment, POWER applying BLEED and SPECIAL flowing into a rush fit the existing resource economy.

**Remaining gap:** Thematic fit does not establish balance or require every talent to use BLEED.

**Next evidence:** Explain each mechanic in one sentence through an existing Carmilla action or resource. Check that the rule, tooltip and observed behavior tell the same story.

Maintain this grade by avoiding extra currencies or unrelated bonuses merely to patch damage gaps.

Design fit · high confidence

### Preserve meaningful costs and weaknesses — B

**An A:** Health/BLOOD and exposure remain meaningful, reduced night healing matters, and the kit does not acquire general armor/shields or an effortless self-funding form loop.

Health costs, reduced night healing, lack of base armor/shields and native TRAIT cooldown remain. Reserve now grants both greater capacity and faster absolute generation; Puncture remains kill-dependent.

**Remaining gap:** Larger pools and generation may reduce health sacrifice too far, especially with Puncture or fast SPECIAL refills. More maximum BLOOD also increases Impalement’s BLOOD-based damage. Measure this on the strongest route as well as POWER.

**Next evidence:** Measure BLOOD gained per kill, overflow, health paid, form uptime and downtime by rarity, day/night and encounter density. Include fast-refill SPECIAL and the leading DEFENSE route, not only POWER.

To reach A, show that access is smoother while players still make consequential spending and exposure decisions.

Projection · lower confidence

### Use the fewest changes that solve the problem — A-

**An A:** Each change addresses an identified problem with understandable rules, minimal special cases and no unnecessary replacement of functioning mechanics.

Reserve returns to its native capacity mechanism with proportional generation; the reset rules are removed. MP loses only the offending bonus and Puncture uses a simple kill reward. Boiling reuses native regeneration with bounded expiry replenishment; its BLEED effect is still unfinished.

**Remaining gap:** Fraction handling and kill attribution still need engine tests. Avoid replacing an unverified behavior with more layered mechanics.

**Next evidence:** For every rule, name the problem it solves and the affected play sequence. Reconsider any rule whose added complexity does not produce observable value.

Maintain this grade by evaluating the current batch before adding compensating mechanics to every remaining red talent.

Design scope · moderate confidence

## Blood Reserve’s contribution

Native BLOOD gains → Larger pool at the same refill pace → Longer ability spending before health is needed

Adds +20/30/40/50% maximum BLOOD and generation at the same rarity. This supports fuel demand directly; it does not reset TRAIT.

Talent ownership only. No full-BLOOD trigger, form gate or internal cooldown. Fractions carry across gains but not beyond a full meter or consume-all.

Common: 100 → 120 capacity, normal hits average 2 → 2.4 BLOOD. Fifty such hits still fill from empty; displayed whole-point gains vary.

Benefits powerful SPECIAL/DEFENSE routes too, and raises the available-BLOOD ceiling for Impalement damage. Test day/night health costs and dense-pack refills.

Without Reserve the native pool and gains remain; Puncture, SPECIAL and normal attacks are still available refill choices.

## Expected run curve

- **Early game:** Keep the existing strong foundation. Blood Rage offers a BLEED path once its quest is completed; later talent picks add resource options. Do not describe the BLEED reward as immediate at level 1 or let kill refueling unnecessarily escalate an already-strong opening.
- **Levels 6–9:** Reserve adds storage and proportionate generation; Puncture can reduce SPECIAL refill dependency after its repair is validated. Onslaught adds optional SPECIAL area damage. Separate packs, weak drafts and isolated bosses. Track actual fuel gained and health paid; TRAIT reset is no longer part of this design.
- **Level 10+:** Lower the MP multiplication peak while preserving the shortcut; retain Winged Form Impalement’s cost improvement and shared fuel/access options. Low-investment POWER still needs a worthwhile role. Removing one multiplier does not prove the mobile MP finisher has stopped dominating.

## What to evaluate next

1. Retest Puncture’s integer-selector repair; validate Reserve’s capacity, proportional gains, fractional carry, cap and reset behavior at every rarity.
2. Live-test the new Life Tap POWER guard and Boiling expiry replenishment/paid trigger, including overlapping regen sources. The native all-source regeneration reader is mapped; finish BLEED only after verifying self/status/prop exclusions and complete direct-hit coverage.
3. At levels 6–9, compare POWER with one generation solution: Puncture versus a SPECIAL charge/cooldown option, then add Reserve separately. Include incomplete drafts, packs and isolated bosses; count forced refill actions and health costs.
4. With Bat Master and little POWER investment, repeat a late encounter and record whether POWER earns its cast time. Compare with completed Blood Rage setup; do not confuse dedicated-build improvement with the low-investment goal.
5. Compare MP with and without Cruel at equal stats and verify the shortcut remains. Compare other endings for clear time, safety and satisfaction, not only isolated damage.
6. Record package hash, starter, talents/rarities, level, day/night, difficulty, items/stats, solo/team context, encounter and observed result. Reuse these eight criteria; no new mechanics are needed to begin this evaluation.

## Source context

- [Author goals, decisions and original quotes](https://github.com/JWZY/carmilla/blob/main/context/conversation-quotes.md)
- [Recorded base-game build baseline](build-baseline.md)
- [Actual 0.4.12 candidate scope](releases/0.4.12-candidate.md)
- [Earlier assessment and superseded additive proposal](power-curve-assessment.md)
- [Earlier rubric snapshot · before the resource rework](design-rubric-before-resource-rework.md)
- [Approved but unfinished Boiling Blood work](https://github.com/JWZY/RavenswatchModManager/blob/codex/carmilla-0.4.12/tools/carmilla_rework/BOILING_BLOOD_HANDOFF.md)

## STRONGEST RECOMMENDATION

**Give low-investment POWER a dependable late-game role.**

First validate Puncture’s repair, Reserve’s proportional gains, the new Life Tap POWER guard and Boiling regeneration. Finish the 20% BLEED effect with verified hit exclusions. Reserve’s former readiness guard is retired. Establish actual outcomes before selecting another rework.

Then test late-game POWER with Bat Master and little POWER investment, against packs and an isolated boss. If it still does not earn its cast time, make one small baseline POWER change aimed at the observed bottleneck. Another required talent would leave that original goal unmet.

Keep the strong early game and health/BLOOD costs intact. Hold further red-talent reworks until this test identifies a gap; no specific mechanic or numerical buff is selected yet.
