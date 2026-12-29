# Targets, loops and opportunities

## Designing a target

A target is a character first. The more specific the person, the more specific (and satisfying) the ways to reach them. For each one, write:

- **Who they are and why they are here today.** The occasion drives the schedule.
- **What they care about.** A prized car, a rival, their mother's cooking, their public image. Every attachment is a handle the player can pull.
- **Movement type**: dweller in a fortress, roamer in public space, or static.
- **Who is around them**: guards, an assistant, a companion.
- **What the level's architecture says about them.** A sleek air-conditioned consulate in a hot, crowded city tells the player its occupant is arrogant before any dialogue does.

IO's Sapienza target was first conceived as a mafia boss and became a scientist tied to his mother; the hideout under the mansion became a lab. Players reported feeling uneasy about killing him, which the creative director took as a sign the character had some depth. A target players have feelings about makes a better level than a generic villain.

## Loops

A loop is the route a target walks and repeats. Write it as a table:

| Stop | Place | Zone | Seconds | Company | Vulnerable to |
|---|---|---|---|---|---|
| 1 | Testing lab | professional | 60 | 2 scientists | overhead rig |
| 2 | Balcony | private | 40 | alone | push, sniper |
| 3 | Office | personal | 90 | 1 guard outside | poisoned drink |

Guidance:

- **Keep loops short.** IO shortened both Sapienza targets' loops after playtests; one had originally walked across town between a church and a cave, and waiting for her was not fun. A whole loop of a few minutes, with stops close together, is a workable starting point (that figure is a rule of thumb, not IO's).
- **Predictability is the gift.** If the player knows the fashion show will end and the host will take the stage, they can plan around it.
- **Never alone for long by default.** A target left unattended for a long stretch is a free kill; IO fixed exactly this in Paris. Brief exposures are fine and reward observation.
- **Each stop offers something different**: a height, a drink, a machine, a moment of privacy.
- **A roamer should pass through spaces of different kinds**, so that players with different access all get a chance.
- **A second routine after an event** (the race ends, the meeting starts) refreshes a level mid-run.

## The recurring question

For every target and every stop, ask: **what could possibly go wrong here, and how could the player take hold of it?**

- The air conditioning fails, so he goes to use his eye drops.
- The satellite dish cuts out, so he goes to fix it himself.
- His prototype is damaged, so he comes to inspect it.

Each is a **lure**: a small disruption the player causes that moves the target somewhere better. Lures put the player in control of the schedule, which suits the fantasy far better than waiting for a walk cycle.

## Authored stories (opportunities, mission stories)

An authored story is a short chain the game can guide a player through. Hitman 2 levels have around half a dozen. They exist so a first-time player has a path through the sandbox and a showpiece at the end.

A good one:

1. **Is discovered in the world**: an overheard conversation, a visible setup, an obviously interesting object. Characters conveniently discuss useful things when the player is in earshot; it is a contrivance, and players enjoy it.
2. **Has several steps** that send the player through different spaces: find an item, reach a place, usually wear a disguise.
3. **Teases onward.** Finding a facial-recognition robot makes the player want a photo of the target. Finding a cannon next to gunpowder suggests the rest. Small promises and temptations.
4. **Ends in a moment** with some poetry to it: the target undone by their own vanity, product or habit.
5. **Often lets the player speak to the target** in character, which is a rare chance for personality.

Some are elaborate (a chandelier dropped on a stage). Some are quiet (posing as the therapist the target is expecting). Quiet ones can be the most memorable.

Design at least one story where the player must **change the world's outcome** to create the chance. In Miami the racing driver loses by default and never visits the podium; to use the podium kills the player has to make her win, or make her rival lose. IO chose that on purpose, because deciding the result puts the player in charge.

### Opportunity sheet

```
Name:
Target:
Discovered by (where, what is seen or heard):
Steps:
  1. [get / do] at [place, zone], needs [disguise or item]
  2.
  3.
Tease along the way (what hints at the next step):
Payoff (what happens, where, who sees it):
Looks like an accident? Leaves evidence? Witnesses?
Wait involved, and how the player can shorten it:
What it costs to build (new animation, dialogue, scripted object):
```

## Systemic kills

Authored stories alone make a level feel scripted. The lead designer's rule: when you play a hitman, the world should feel full of ways to kill people, with accidental death waiting round every corner. The balance is making the means plentiful while keeping the act hard, which is what guards and witnesses are for.

Inventory, per area:

- **Consumables to poison**: a drink, a meal, a medicine, an IV line. Lethal poison kills; an emetic sends the target to a bathroom, alone.
- **Things overhead**: lights, rigs, loads, statues.
- **Edges**: balconies, wells, cliffs, railings, open hatches.
- **Electricity and water**: a puddle and a cable.
- **Gas and fire**: a stove, a heater, something the target will light.
- **Machines**: lifts, presses, vehicles, stage equipment.
- **Distractions**: radios, fuse boxes, generators, taps, coins.
- **Places to put a body**: bins, lockers, freezers, water.

Place poison near what the target consumes and tools near what can be sabotaged, but one room away, so each use costs a little trespass.

## Waiting

Schedules create waiting, and waiting is the genre's standing problem. IO's own answers:

- **Make NPCs hurry** once the player has set something in motion.
- **Offer a start position later in the timeline** for players who know what they want.
- **Give the player a way to end the event**: disqualify a driver and the race is over.
- **Turn the wait into something the player controls** wherever possible.

List every wait in the design and write its shortcut beside it. If a wait has no shortcut, shorten the loop.

## Objectives that are not people

Sapienza's third objective, destroying a virus sample, worked the first time and became a chore on replays; it did not feel like a hit. If a level has a non-target objective, give it the same breadth of methods as a target, or make it optional.

## Replay

Each map is meant to be played many times in different configurations. Build in from the start:

- several start locations and exits, some earned
- a challenge list that hints at kills without explaining them
- constraint runs: suit only, no disguises, sniper only, never spotted
- enough named, patrolling minor characters that other missions can be staged in the same map

IO designs the sandbox first and trusts that a well-perforated, organic level will have room for extra missions later. They do make one pass to ensure there are enough distinctive minor characters, and they use heatmaps of where players spend time to decide where later content should go.
