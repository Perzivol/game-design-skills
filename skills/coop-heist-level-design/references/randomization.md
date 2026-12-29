# Randomization

Heists are replayed far more than they are first played. Randomization is what stops a crew from running the level on memory, and the Payday team treats it as a core pillar: every design decision is examined for what it could vary. Most of this file follows Jason Mojica's account of designing Murky Station for Payday 2.

## The rule: it must change play

Randomize things that change the route, the plan or the risk. Ask of each candidate:

- Does it change where players go?
- Does it change what they must do, or in what order?
- Does it change which route is safe?
- Will players notice and talk about it?

Changing every cup and car in the level fails all four. Mojica's view is that cosmetic randomization has diminishing returns and can spoil a carefully planned space. A third entrance might be worth it; a hundred prop swaps are not.

## Rank before building

List every objective, write the randomization each could have, and rank by effect on play against cost. Murky Station's list, with its designer's priorities:

| Objective | Possible variation | Priority |
|---|---|---|
| Break into the yard | Breach locations | Low |
| Find the right train car | Train configurations | High |
| Hack into the car | Which side the panel is on | Low to medium |
| Open the vault door | Four door and key types | High |
| Find the keys | Up to 40 hiding places | Medium to high |
| Secure the loot | Two escapes, one chosen per run | Medium |

Effort went to the high rows: train configuration, vault doors and key placement, because those decide how players move through the main space. Forgetting to rank is a common way for a junior designer to lose a whole schedule.

The result was roughly 600 train configurations, 2,000 vault door combinations and 256 sub-objective configurations, with one of two exits picked each run. Large numbers come from multiplying a few well-chosen groups, not from randomizing everything.

## What is worth randomizing

Roughly in order of value:

1. **Where the objective is** (which car, which vault, which office holds the server).
2. **Which variant of the obstacle** (door type, lock type, which tool is needed).
3. **Where the key items are** (keycards, codes, tools).
4. **The exit.**
5. **Camera positions and which are active.**
6. **Guard routes and counts.**
7. **Which doors, windows and shutters are open today.** Party Powder has a shutter that is sometimes open, and guards patrol differently when it is.
8. **Spawn or approach point.**
9. **Events** (a late delivery, a civilian who wanders in, a power cut).
10. **Loot quantity and bonus loot.**

## Build it as prefabs

Do not hand-script each possible location. Mojica's method:

1. Break each sub-goal into a self-contained point of interest.
2. Build and script it once, as a prefab.
3. Place the prefab at many candidate locations and activate one (or move one prefab to the chosen spot).
4. Use rotation and mirroring for extra variants where the piece is asymmetric.

One scripted prefab per objective type means one thing to maintain and far fewer bugs than many hand-built copies. Murky Station used one prefab for train interiors and placed it once per vault door type.

Give each variant a **distinct look and sound**, so players can identify it from a distance or by ear. Variation the player cannot perceive in time to act on is just noise.

## Placement rules for random items

For every slot where an item may appear:

- It should present a small challenge and invite more than one approach.
- Keep most slots central to the layout, near chokepoints and interesting traversal.
- Keep slots away from the players' safe zones.
- Put a few on the outskirts for a change of pace: open ground poses a different problem from lanes.
- Sometimes the items will land close together and sometimes at opposite corners. That swing is part of the appeal, within limits.

Then do a **clean-up pass** on the logic: exclude combinations that are trivially easy, impossible, or miserable. Rules such as "never all three keys in one room", "never the keycard inside the room it opens", "the two exits are never both behind the same locked door".

## Random must stay fair

- Every outcome must be completable. If loot is randomized, guarantee enough to finish.
- Never let randomness alone decide success. It should change the plan, and the crew's play should decide the result.
- Seeded randomness lets a crew retry the same layout and lets a designer reproduce a bug. In Payday 3 the random elements are fixed for a lobby, so a restart gives the same layout.
- In co-op, the host decides and everyone sees the same thing.

## Testing

All those combinations cannot be tested one by one, and the Payday team does not try. Their approach:

- Build so that about 90% of the level is identical and solid in every configuration.
- Keep each random element in one prefab, so a fix applies everywhere.
- The designer is the first line of QA and tests their own work thoroughly.
- Hunt for edge cases: the worst key spread, the longest haul, the exit furthest from the take.

Add debug controls early: force a seed, force a specific outcome for each group, print the chosen configuration on screen.

## Scaling with difficulty

Difficulty can turn the dials on randomness. Examples from Payday 3's Delivery Charge:

- kinder random placements on lower difficulties
- more key items placed on easier settings, so the search is shorter
- gates and doors open on easy, locked or randomized on hard
- some traversal points randomly unavailable on hard
- fewer waypoints on the top settings

## A randomization table

| Group | What varies | Options | Changes route? | Changes plan? | Visible when | Rules and exclusions | Priority |
|---|---|---|---|---|---|---|---|
| Vault location | Which of three rooms | 3 | Yes | Yes | On entering the back corridor | - | High |
| Keycard | Which staff member or desk | 5 | Yes | Somewhat | By casing | Never in the vault lobby | High |
| Exit | Alley van or garage car | 2 | Yes | Yes | Announced at the take | - | Medium |
| Cameras | Which 4 of 8 are live | 70 | Somewhat | No | By casing | Always one on the vault lobby | Medium |

In the layout spec, list these under `random`. The lint tool multiplies them out and warns when a group has only one location.
