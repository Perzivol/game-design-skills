---
name: social-stealth-sandbox
description: Designs Hitman-style assassination and infiltration sandboxes - dense, replayable levels where the player hides in plain sight, studies clockwork routines and engineers an outcome. Covers location fantasy, targets and their loops, public and private social spaces, snail-house layouts with Swiss-cheese shortcuts, disguise and access ladders, mission stories and opportunities, systemic accident kills, NPC population and enforcers, and replay hooks. Use this whenever the user wants a level like Hitman, World of Assassination, Blood Money, Dishonored or Deus Ex; mentions social stealth, disguises, hiding in plain sight, target routines, opportunities, immersive sim levels, infiltration sandboxes or clockwork NPC schedules; wants a mansion, embassy, party, hotel, museum, race or festival level with many ways in; or asks why a stealth sandbox feels linear, oppressive, empty or pointless to replay. Use with level-design for general process and environment-design for the art pass.
---

# Social stealth sandbox design

A Hitman level is a small, dense, believable place running on a schedule, which the player learns and then bends. The player is rarely hiding behind a wall. They are standing in the room, dressed as a waiter, waiting for a moment they arranged. Designing one means designing everyday life first and the murder second.

This skill encodes what IO Interactive's designers have said publicly about how they build these levels, organised into a process. `references/sources.md` says which statements are theirs and which are working heuristics added here. Treat their rules the way they do: as guidelines to push against, since a level that follows every rule looks like every other level.

## What makes this kind of level work

1. **A place people recognise.** The player already knows how to behave at a party, a hospital or a bank. The level borrows that knowledge to teach its rules without a tutorial.
2. **A world that does not wait for the player.** Characters keep schedules whether or not anyone watches. Because the schedule is reliable, the player can build a plan on it, and the plan works.
3. **Freedom to stand and look.** Large areas where the player is allowed to be, from which they can observe, overhear and think.
4. **Depth behind the public face.** Staff areas, private rooms and one or two personal spaces, each needing more nerve or better access.
5. **Many answers, some authored and many systemic.** Guided story kills for the first visit; poison, accidents and opportunism everywhere for the tenth.
6. **Mastery by shortcut.** The first visit is a long walk. Later visits use windows, pipes and back doors until the level feels small.

## Process

Work through these in order. Each step's detail is in the reference file named.

### 1. Location fantasy

Start from "wouldn't it be cool if the player went to...". Good candidates are events and institutions with a public face and a hidden back: a fashion show, a race, a hospital, a consulate, a vineyard, a bank. A strong choice lets the player explore the parts of a familiar place they are never normally allowed into.

Bounded places (a mansion, a hotel) are easy for players to hold in their heads. Unbounded places (a town, a market) make exploration feel organic and are harder to scope. Give the place a **contrast** that does thematic work: idyllic town over secret lab, serene spa over morgue.

Research remotely and thoroughly: floor plans, street-level imagery, videos of the event. Then write the experience goals. Use the level-design skill for the general pre-production steps.

### 2. Targets

Design the people before the building. For each target: who they are, why the player will not feel bad (or will), where they spend time, and what they want today. Classify movement:

- **Dweller**: stays inside one secure location (a "fortress"). The challenge is getting in.
- **Roamer**: moves through public or semi-public space. The challenge is getting them alone.
- **Static**: does not move at all. The challenge becomes entirely about access and method. Use sparingly.

Give two targets different types and different halves of the map. Then ask IO's recurring question for each: **what could possibly go wrong here, and how can the player get a grip on it?** Every answer is a lure or a kill. See `references/targets-and-opportunities.md`.

### 3. Social space map

Zone the whole level by what the space expects of people, using the six kinds of space from Mette Podenphant Andersen's analysis: public, public with a purpose, public with rules, private, professional, and personal. A level that uses all six feels varied; one that uses only the hostile half feels oppressive. See `references/social-spaces.md`.

### 4. Layout: snail house with Swiss cheese

- **Snail house**: wind one obvious, signposted route through the whole place in a compact footprint, so reaching anything takes a real walk and the level feels larger than it is. This is the first-timer's route.
- **Swiss cheese**: perforate it with shortcuts between the coils: windows, drainpipes, fences, back doors, vents. This is the veteran's route.
- **No dead ends.** Nearly every room gets two exits (toilets and closets excepted), so the player is challenged but never stuck. Two exits also mean every space has two entrances.
- **Several ways into every fortress**: the front door, the staff door, the garage, the roof, the neighbouring building.
- **Dividers need crossings.** If something splits the map (a track, a river, a wall), scatter many crossings along it.

Write the layout as a spec and check it:

```bash
python scripts/layout_tool.py lint layout.json --profile sandbox
python scripts/layout_tool.py svg layout.json layout.svg
```

Schema and checks are in `references/layout-tool.md`; `assets/example-sandbox.json` is a worked example. The sandbox profile warns about dead ends, single chokepoints, too little free space, missing shortcuts and a broken access ladder.

### 5. Disguise and access ladder

List who would really work here, and turn the useful ones into disguises. Layer what each one opens, and place them so that the best is not the first one met, which would waste every tier beneath it. Inside a fortress, raise the clearance needed floor by floor. See `references/disguises-and-access.md`.

### 6. Population and security

Every NPC needs a reason to be where they are. Add the general population early. Add **enforcers** (the few who can see through a given disguise) late, during playtesting, and tune each one's position and facing until the difficulty is the enjoyable kind. Scatter small classic stealth problems throughout: a guard at a door who needs distracting, a technician beside the fuse box. See `references/population-and-security.md` and, for room-scale stealth theory, `references/stealth-space.md`.

### 7. Opportunities and systemic kills

Write three to six authored story threads per target: multi-step chains that need an item, a place and usually a disguise, and end in a memorable moment. Seed them with overheard conversations and visible teases. Then fill the world with unauthored means: things to poison, things to drop, things to push people off. Authored stories deliver showpieces; the systemic layer is what makes the level feel full of possibility.

### 8. Time

Schedules make the world live, and they also make players wait. For every wait in the design, provide a way for the player to shorten it: a lure that summons the target, an action that ends the event early, a starting position later in the timeline. Keep target loops short; long travel between a loop's stops is waiting in disguise.

### 9. Iterate

Boot the level as many times as possible before it ships. Look for places where a target is alone for too long (too easy), enforcers that make a route miserable (too hard), and sightlines that give away a sniper shot for free. Then test the constraint runs: suit only, no knockouts, sniper only. Expect players to manage things that looked impossible.

## Output

For a design request, produce a sandbox design document from `assets/sandbox-design-doc-template.md`. At minimum:

1. Location fantasy, contrast and experience goals.
2. Target sheets, with loops as timed tables.
3. The social space map (the layout spec, its lint result and the drawing).
4. The access ladder as a matrix of disguises against zones.
5. Opportunity sheets and the systemic kill inventory.
6. The time plan: every wait and its shortcut.
7. Start locations, exits and replay hooks.
8. Playtest questions.

When asked to review a level, lead with the social space balance and the number of independent routes into each fortress, then loops and waiting, then the access ladder. Those four explain most complaints.

## Scoping for a small team

A full-size Hitman map has hundreds of NPCs and years of iteration behind it. The structure survives being shrunk:

- one building and its grounds, one target (a dweller), one optional second objective
- four to six zones that still cover the range from public to personal
- three disguises on a clear ladder
- three authored opportunities and a dozen systemic interactables
- twenty to forty NPCs with simple two-to-four-stop loops, and a crowd that is mostly static
- one obvious route, three or four shortcuts

`references/building-it.md` covers what the systems underneath need to do and how to stage the work in Unreal Engine.

## Reference files

- `references/social-spaces.md` - the six kinds of space, how to map them, what goes wrong with too few
- `references/targets-and-opportunities.md` - target types, loops, lures, authored stories, systemic kills, managing waiting
- `references/disguises-and-access.md` - building the ladder, tiers inside a fortress, rules to decide
- `references/population-and-security.md` - NPC purpose, crowds, enforcers, micro stealth moments, difficulty tuning
- `references/stealth-space.md` - room-scale stealth: safe and exposed elements, recovery, orbits
- `references/building-it.md` - systems checklist, small-team scope, Unreal Engine staging
- `references/layout-tool.md` - layout spec schema and lint checks
- `references/sources.md` - who said what
