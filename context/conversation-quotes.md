# Original conversation excerpts

Selected excerpts from the working conversation and the community discussion
supplied by Javan. Captured 28 November 2026; this is not a complete transcript
export. Wording and typos are retained. HTML entities are decoded and layout is
normalized. Explanatory notes outside blockquotes describe what is current.
Community message times have no supplied calendar date. No additional attribution
is inferred.

## The original working brief — Javan

> so I want this to be a workking session, specifically doing another hardening pass for the list of talents where they curretnyl live, what they currently affect, and what they synergize with.

> scarlet is an example of a very very well designed character, aladdin is a really really well designed character, so those are the golden examples of "traits and talents that work well across a broad spectrum of builds"

> okay that's not bad, but what I wanted is for all of the talents across scarlet, aladdin, and carmilla to be on the same page, and it's just a big table that shows basically
>
> dash talents, there's fano f kniives, cruel strikes, leaping strike
> power talents there's djinn fury, blood rage, devourer etc
>
> stuff like that, that's all I really want, just a simple table that lists stuff by section, if there's a talent that double dips, show it in both pls

The current site preserves the requested simple comparison and the explicit
later grouping overrides recorded in [decisions](decisions.md).

## Early veteran-player feedback — name not supplied

> so like for example blood rage (starting talent) doesnt synergize with injection... for some reason.. clear design flaw if you asked me

> blood reserve is completely artificial, only impalement ultimate TRULY benefits from it.

> bleed ticks only for 5 seconds I believe, +-, so flesh rip and furious tempest have almost zero synergy.. by the time you stack your tempest, bleed fades out so your flesh rip is offline and you rely on your teammates applying bleed

These were early observations, not controlled findings. Blood Rage's current
replacement reward covers orb/explosion hits including Injection and is confirmed
correct. The no-refresh BLEED timing concern remains historical design context;
it must not be used to claim the reworked reward fails. An unrelated resolved
compatibility concern from the same message is intentionally not repeated, per
the author's later instruction to remove it from ongoing context.

## Rework goals — Javan

> Carmilla has an absurdly strong level 10+ due to Mass Punishment + Cruel Strikes, very strong early game due to Bat Master + Blood Orb base damage, and a weaker level 6-9.

> She has a more volatile talent pool compared to other heroes, with a lot of talents that are incredibly underwhelming.

> At the same time she has a very strong theme with BLEED application, using BLOOD/HEALTH as resources, high mobility as a Dhampir. Meaningful limitations such as the reduced healing at night, and the lack of access to armor and shield in her base kit. These must be respected as part of her core identity.

> 1. Reduce outliers - Cruel Strikes + Mass Punishment is overtuned, and yet Cruel Strikes is very underwhelming in isolation
> 2. Ease her power curve when Cruel Strikes + Mass Punishment isn't selected together
> 3. Make her POWER useful late game even if uninvested
> 4. Respect the deliberate limitations in her kit

The later concrete build assessment qualifies the broad midgame statement:
DEFENSE + ULTIMATE is described as extremely safe throughout, while weaker
alternatives need separate evaluation.

## Cruel Strike × Mass Punishment — supplied community exchange

Javan's question:

> Before I nerf mass punishment + cruel strikes, what’s the current issue with it? Is it because the cruel strikes modifier is multiplying the mass punishment base damage?

**Heredos · 3:20 PM**

> Both are multiplicative with each other also hitting 4 hits normal makes less damage than cheating with this talent to reach final combo

**Pam · 3:23 PM**

> it's probably the highest base damage value only requiring a single talent to be enabled (cruel strikes), it also has massive 360 AoE combined with dash, it makes it a camp clearing ability that moves fast don't bring up gepetto unstable please I didn't test it, but the values I picked for the No fun allowed patch were 100 to 250 (instead of 400+ ?)

**Heredos · 10:10 PM**

> Base 1st hit 35 multiplayer mass multiplayer 4.2 (make mass 183 ) add Cruel Strike now it’s 500

**Heredos · Follow-up**

> My immediate fix make Cruel Strike add negative multiplier similar to how Flora dodge from Romeo works 40% of base to 70% of base instead of 125 to 175

These are original player reports, preserved verbatim. On 29 November, Javan
corrected the example:

> 35 x mass punishment multiplayer 5.2 (make mass 183 ) add Cruel Strike (175%) now it’s 500

Using that model, 35 × 5.2 is 182 (the quoted 183 is approximate), and applying
+175% gives 500.5. Additive bonuses give 243.25. This is arithmetic under the
author's stated assumptions, not a measured engine formula. Pam's separate patch
numbers and Heredos's blanket modifier reduction are not selected values.

## Community ideas, supplied by Javan

The original message introduced these with “(I'll just throw some thoughts your way)”.

> - something like "press Trait during Power to sacrifice HP to apply bleed would be really cool"
> - Life Tap should work during power
> - Blood Rage could trigger a Power Explosion when utilizing Trait like this
> - the blood orb should collect Health Orbs
> - buff Blood Reserve to give + 20 / 30 / 40 / 50% max Blood Pool and scale blood generation by the same amount, so you hit 100% Blood in the same amount of attacks
> - Reset Trait cooldown when reaching max blood
> - Reduce Trait cooldown by 0.2 seconds for every second of Trait uptime
> - Boiling Blood should refresh regeneration (either when the effects runs out, or just every second of sacrificing hp)
> - raise the base attack finisher's damage
> - a talent that allows her to extend bleed would be really cool (but there would also be some ridiculously strong combos with Merlin and Scarlett)
> - a talent that applies vulnerable to all bleeding enemies nearby when initiating trait (or pressing life tap)

Later feedback in the same supplied context:

> - razor claw - build blood over time from bleeding enemies
> - puncture - if you're full blood give it the vadjra treatment
> - blood reserve - the more she has the more dmg
> - spends extra overflow blood to enhance damage

These remain proposals except the existing Life Tap input-path attempt. The
“vadjra” analogy has no defined trigger/effect. The resource rates, caps,
attribution, cooldowns and recursion rules were not specified.

## Explicit mechanical requests and corrections — Javan

### Onslaught

> I want to make onslaught trigger on a dash, after using special, and scale off of special damage.

> I want to change the onslaught NOT copy talent effects, it should just be a flat damage that it does, it should only do a fraction of the damage of special;'s bite, not its effects.

When asked for Common / Rare / Epic / Legendary fractions:

> 30,40,50,60%

> it should only do 15 to everything in its path across all rarities. onslaught should also NOT do the 1 second hit-stun.

### Seductive Provocation

> I want to make seductive provocation proc at the end of a dash

When asked about its existing internal cooldown:

> Keep the existing internal cooldown

The moving-dash-end request has not shipped. A later boss-confirmation message
quoted the then-pending status before correcting it:

> Boss filtering changed in data; live boss status application is unconfirmed.
>
> - this is confirmed for seductive provocation btw - pls update on both the release page, in the context docs, and on this local site

### Life Tap

> right now activating life tap interrupts other skills, can you make it in the mod so life tap doesn't interrupt other skills to activate? just the life tap activation, the regular trait press should still have the existing channel / animation etc.
>
> the idea is you should be able to life tap during a power channel for carmilla. fix that pls

Animation removal is confirmed. The separate 0.4.11 route for keeping the same
orb active is still awaiting a live result.

### Blood Rage — superseded fixed-total proposal and current confirmation

> can you rework blood rage's quest reward so instead of "Repeating this action increases POWER explosion damage by +**80 / 100 / 120 / 140**%" - it's instead applying "20/25/30/35" as bleed damage, for both the orb channel and its explosion? so it's not focused on the explosion, but rather applying a status effect.

The clarification was:

> Total BLEED damage

That fixed-total request was later superseded by the release description supplied
from the other machine:

> **(New Behavior) Blood Rage:** On quest completion, POWER’s orb hits and explosions apply **40/50/60/70%** of each hit’s damage as **BLEED over 5 seconds**.

The latest confirmation:

> blood rage tested and confirmed correct btw. everything looks good on that stuff. pls update everything

### Blood Reserve — retired speed experiments

The initial capacity replacement decision was:

> Replace capacity with 10/15/20/25% attack speed

A later request switched the stat:

> make blood reserve give extra movement speed instead of the current attack speed bonus instead

The latest decision supersedes both:

> also can you REVERT blood reserve to tehe vanilla behaviour for now? I don't think I'm gonna use the movespeed increase in the end, since movement speed isn't a part of carmilla that needs more buffs. update in all documentation and notes pls.

Current behavior is vanilla +20/25/30/35% maximum BLOOD, without a speed threshold.

### Crimson indicator

> Exact rarity scaling and final crimson indicator still need checks - this is confirmed too, I need to iterate on the specific asset / colouring for this though. can you pull up what the current impelmentation is? the issue I find with the current colouring is it's too pink, and I want it to be more crimson / dark red. do you know what the current "code" is for rendering it, and if I can see it live here without running the actual game?

> colour study looks good - let's use crimson for it, that looks good. update the file values in the package, then delete the onslaught page in the site

The existing trigger/rarity/indicator was confirmed; the newly approved palette
was selected from a browser study, packaged, and still has a separate native
appearance check. Those are different claims.

### Other earlier changes

> make razor claw also have a 15% faster attack speed bonus as a baseline, in addition to its existing effect

This addition was later reverted in the release handoff. Razor Claws is vanilla.

> **make her (ULTIMATE Ability) Impalement: no longer** consumes BLOOD WHILE in Winged Form (used to be the case, then was changed to consume blood while in winged form, so we're reverting that)

Implemented with available-BLOOD damage scaling retained; dedicated live comparison
remains open.

## The three concrete builds — Javan

> the first one is her strongest meta build today, and it's extremely safe and powerful and gets you through the game very easily.

> the 2nd one is her special build, but usually people still go bat master as the starting talent due to the increased speed + scouting + stealing potential

> 3rd one is her power build, weakest of the 3. blood rage today is super meh, and most peopel still go bat master for icnreased speed as their starting talent. also blood lash + cruel strikes + mass punishment is the better choice today, since this video was made before the current implement nerf, blood lash + cruel strikes + mass punishment are just that good of a combo that it triviailizes the last 1/3 of the game.

> like if I were to rate their relative power, defense + ult is a 10, special build is a 8, power build is a 4

> so this is kinda like, which traits are the ideal today. I want to keep in mind what's already strong and these are her concrete build paths.
>
> so know what the current state is today before we dive into further reworks

“implement nerf” is preserved as supplied; the accompanying build context
interprets this as Impalement. The three [original screenshots](images.md) and
[matched icon lists](../docs/build-baseline.md) are retained. Ratings describe the
author's base-game assessment, not measured mod balance.

## Publication request — Javan

> can you push just the site to my personal site? [https://github.com/JWZY](https://github.com/JWZY)
>
> like, have github pages setup and have it be available at javanwang.com/carmilla.
>
> this may require you to open a new repo, just call it carmilla for now. and also in that same repo upload the current context, working info, with a lot of detail and context, capture the original quotes, and images if you can as well from the convo so far, pertaining to the 0.4.11 release

## 29 November — current direction, assessment before implementation

Javan:

> I want to keep seductive provocation as is for now, the fact that it works with bosses has felt like a meaningful improvement, but it's still a bit awkward to use, but it does fill the gap of applying status effects and stagger in the mid game, which works great tbh!

> Full BLOOD while in normal form refreshes your trait cooldown. This effect can happen once every 20/17/14/11 seconds.

> boiling blood: should trigger via life tap as well

> make Mass Punishment's damage bonus additive with Cruel Strikes, instead of multiplicative

> but before you impelment these 3, I'm curious how it will impact the overall power curve, since I'm nerfing her most potent level 10 build of cruel strikes and mass punishment without buffing the other utlimates.

> so I'm wondering if the two tweaks I'm making there with blood reserve and boiling blood - if they actually hit the design goals, and with ALL of the tweaks combined, so these three + the stuff that's in current 0.4.11, if this actually hits and addresses the main design goals I had in mind?

> or is this still missing the mark and I'm iterating away or diagnonally from my design goals?

The [assessment](../docs/power-curve-assessment.md) separates design predictions
from reported playtests. No gameplay change was made during this assessment.

## 29 November — selected MP implementation

Author, superseding the earlier additive-stacking proposal:

> okay so let's implement option 3 as part of the next release, so the damage multiplier isn't there but the shortcut interaction from vanilla is retained

The behavior clause resolves the option number: remove Cruel Strike’s damage
bonus from MP only; preserve the vanilla shortcut. It does not authorize a
one-hit MP replacement, reduced hit count, new MP cooldown or global Cruel nerf.
The 0.4.12 candidate implements this exception. The first additive request above
is retained verbatim as historical context.

## 29 November — resource rework and designer’s explanation

Author, new implementation request:

> change Puncture behaviour to - "Each kill grants Carmilla 7/10/13/16 BLOOD" and pls implement.
>
> let's implement the Blood Reserve change as well, to "Full BLOOD while in normal form refreshes your trait cooldown. This effect can happen once every 20/17/14/11 seconds"

Author, explaining the intended build relationships (original wording):

> I'll explain the designer's thinking around this.
> so blood rage, in its reworked form - mostly allows the player to have easy access to bleed as enabler early on, and it works REALLY well with power, but benefits Special builds as well since you can just use a quick cast of power to apply bleed, then chain into special.
>
> special is safe and good and has greatr single target, but with the onslaught change special gets a bit more AOE damage as well - so it's a more rounded package now too, if the player decides to get onslaught.
>
> the main gap with Power, is it requires too many things, bleed, more damage, and blood generation. blood rage solves for bleed at L1 if chosen, furious tempest and Flesh Rip both give more damage, and blood generation can be solved by Puncture, or if the player wants they can get more speicla charges or special cooldown too for more blood generation but it's no longer a "requirement", beucase right now if you want to play POWER you need at least 1 special charge or special cooldown or raven's effigy, so it needs a lot more ingredients to start performing, this makes it slightly less reliant on other stuff
>
> also blood resreve would be really good with power or just a generally good talent for camrilla across all her builds since her winged form gives a lot of utility and speed and enables big combos etc.
>
> I think these tweaks would really up her overall power profile and performance in the mid game without relying on flat universal modifiers

Editorial qualification outside the quote: the implemented Blood Rage reward
begins after quest completion; its selection at level 1 does not immediately
apply BLEED. Puncture and Reserve support the stated direction, but are newly
implemented and untested. Their impact is a design projection, not new build
ratings. Blood Rage and Life Tap remain mutually exclusive normal starters.

Author, follow-up:

> so with this, can you update the site, and then update the rubric as well, after you're done with the latest package release

> then also tell me the status, of like, what's implemented and untested


## 30 November — Reserve readiness guard approved but unfinished

Author:

> can you make it so blood reserve's proc is only activated if the trait is not already ready?

After being told that native TRAIT cooldown/readiness data was unavailable and
asked whether the game machine could be accessed, the author replied:

> not currently, can you flag that for now in the files, I can hand it off to another agent that does have access to finish it off. you can do everything else but just flag it's unfinished, make sure it's clearly annotated in the files etc

Editorial status: approved behavior, unfinished implementation. The current
0.4.12 ZIP still allows a wasted ready-TRAIT proc. The
[handoff](trait-readiness-handoff.md) prepares the next agent without claiming a
new gameplay change or playtest.


## 30 November — six-second Onslaught window approved

Author, after discussing the inherited three-second timer and Jinn Charge:

> sure let's make it arm for 6 seconds in this release

Implemented in the 0.4.12 candidate as a timer-only gameplay change, with matching
tooltips and patch notes. The next DASH still consumes the armed rush. This is
an explicit design choice, not a measured Jinn Charge duration: its public card
has no duration, and its native timer is unavailable here. Package checks passed;
live expiry, rearming and indicator timing remain to verify.

## 30 November — normal claw finisher revision

After the normal ATTACK chain was identified as four 6-damage hits and a
24-damage finisher with 4 BLOOD / 8 stagger, the author requested:

> in this patch, can you bump all of the finisher values up by 25%? re-release the package,
>
> then regenerate the "changes from base game notes" I can put on the site

Interpretation implemented: the normal claw finisher’s three reported values,
30 damage / 5 BLOOD / 10 stagger. This does not raise ultimate base values.

## 30 November — latest author direction (captured verbatim)

> Change the cruel strikes description to its vanilla form, aka remove the 2nd part where it says "The damage bonus does not apply to Mass Punishment."

> revert blood reserve's functionality to its vanilla form, and instead make it buff Blood Reserve to give + 20 / 30 / 40 / 50% max Blood Pool and scale blood generation by the same amount, so you hit 100% Blood in the same amount of attacks. so you have more fuel at all times with this.

> also make Boiling Blood should refresh regeneration, and give it a secondary effect, while regen is active, abilities inflict bleed (that's 20% of the hit's damage)

Clarification on eligible regeneration sources:

> Any active REGENERATION

Implementation annotation: Reserve and the description are in the local candidate.
The supplied game folder then enabled Boiling regeneration replenishment and a
POWER-specific Life Tap guard; both are untested. Boiling’s 20% total direct-hit
BLEED over five seconds remains unfinished. Original quotes above do not imply
live implementation or confirmation.

## 30 November — supplied native game data

> okay try this - because I think there's some stuff you stil lneed to hook up that's unfinished right?

The author supplied Ravenswatch-mb for read-only investigation. It is a partial
corpus; original game files and saves were not modified. Current findings and
remaining work are recorded in current-0.4.12.md and the implementation
NATIVE_HOOK_EVIDENCE.md handoff.

## 1 December — Boiling Blood scope correction

> Don't make life tap trigger boiling blood- that's out of scope. can you remove the boiing blood bleed portion for now?

Current interpretation: retain regeneration replenishment during continued
health sacrifice. Remove the paid-Life-Tap hook entirely, and defer the BLEED
secondary effect. That effect was never packaged; it is now removed from active
release requirements and recommendations. Earlier quotes remain historical.
