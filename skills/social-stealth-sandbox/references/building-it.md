# Building it

## The systems a sandbox level depends on

A social stealth level is mostly systems meeting a place. Before designing a full level, confirm which of these exist and work, and design only for those.

| System | Minimum for a prototype | Notes |
|---|---|---|
| NPC schedules | Walk between points, wait, play an idle action, repeat | Needs to be deterministic so players can learn it |
| Perception | Sight cone with distance and a suspicion meter that fills over time | Instant detection removes the hunted state |
| Zones | Volumes tagged with a zone kind and the access tier allowed | Drives trespassing |
| Access state | The player's current tier (disguise, card, identity) | One integer and a list of exceptions is enough to begin |
| Reactions | Notice, investigate, raise alarm, flee, return to routine | Returning to routine matters most: the level must recover |
| Interactables | Poison, sabotage, distract, push | Build one of each kind before authoring many |
| Lures | An interactable that changes a target's next stop | The core of player control over time |
| Feedback | Zone name on screen, suspicion indicator, who can see through you | Players cannot plan around rules they cannot see |

Decide the disguise rules (see `disguises-and-access.md`) before building a second room.

## Order of work

IO's levels are owned by one person who acts as a small-scale director for that map, and the level designer touches everything from layout to final clean-up. On a tiny team that person is also the scripter.

1. **Paper**: location, target sheets, bubble diagram, social space map, access matrix. Sumo Digital's designers on Hitman 2's Colombia worked through possibilities as flow diagrams on paper first, since problems are cheapest there.
2. **Layout spec and lint**, then a drawing to argue over.
3. **Greybox** with zones as coloured floors. Walk the obvious route and time it.
4. **Targets in, loops running.** Placing targets and running their loops exposes problems paper cannot. Do this as early as possible, with placeholder characters.
5. **Workers and guards**, then the micro stealth moments.
6. **One opportunity end to end**, to prove the pipeline, before writing the others.
7. **Systemic interactables** across the level.
8. **Enforcers and tuning**, in playtests.
9. **Art pass**, keeping thresholds legible (see the environment-design skill).
10. **Clean-up pass**: walk every route, break every door, try every constraint run.

## Small-team scope

The smallest version that still feels like the genre:

- **Place**: one building with grounds. About ten to fifteen rooms across two floors.
- **Zones**: public grounds and lobby, one public-with-rules room, a staff area, a security room, one personal room.
- **Target**: one dweller with a four-stop loop of two to three minutes and two lures.
- **Access**: guest, staff, security. Three tiers.
- **Routes in**: front door, staff door, one hidden (a window or a roof).
- **Opportunities**: three, one of them quiet.
- **Systemic**: about a dozen interactables: two poisonable items, two things overhead, two edges, three distractions, three body containers.
- **People**: twenty to forty, most of them a static crowd; eight to twelve with loops.
- **Replay**: three start points, two exits, a short challenge list.

Cut rooms and opportunities before cutting the range of zones. A level with all six kinds of space in miniature reads as the genre; a level of ten restricted corridors does not.

If convincing character animation is expensive for the team, lean on poses and props: NPCs that stand at stations, turn to face things, and move between a few points with a plain walk. Put the expression into dialogue, sound and what the environment says about people.

## Unreal Engine staging

General UE5 practice; confirm details against the engine version in use.

- **Zones**: trigger volumes or tagged volumes carrying a zone kind and tier. Colour the greybox floors to match, so the social space map is visible in the editor.
- **Schedules**: a list of stops per NPC (location, facing, duration, animation), run by a behaviour tree or state tree. Smart-object style "stations" let several NPCs share a set of places to work. Keep schedules data-driven so loops can be retimed without touching logic.
- **Perception**: the engine's AI perception component gives sight and hearing events; add a suspicion value that accumulates and decays on top of it.
- **Lures**: an interactable sets a flag that a target's schedule checks at its next decision point.
- **Navigation**: one navmesh, with doors as link points that respect access rules for NPCs.
- **Layout to greybox**: `scripts/layout_tool.py unreal layout.json blockout.py` writes an editor Python script that places floors by zone and walls with door gaps. It has been checked as valid Python and has not been run in an editor by the skill's author, so expect to adjust it on first use.
- **Debugging views** are worth building early: draw each NPC's loop and current stop, each zone's kind, and who can currently see the player.

## Playtest questions for this genre

- Where did the player first stand still and watch? Was there a good place to do so?
- Which entrance did they find first? Did anyone find the hidden one unprompted?
- How long before they saw the target? Before they understood the loop?
- Did they notice a threshold before crossing it?
- Where did they wait, and for how long? Did they know a way to shorten it?
- When caught, could they recover?
- On the second run, did they do something different, and take a shortcut?
