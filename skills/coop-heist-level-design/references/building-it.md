# Building it

## Production order

Starbreeze describes a heist's path as: an idea for a location or heist experience; a paper design covering overview, objectives, layout and high-level story; a greybox to feel the player experience, objective flow and combat; then objective scripting and art in parallel; then polish. The further along it is, the harder large changes to objectives, voice lines or flow become.

For a small team:

1. **Mode decision** (stealth, loud, mixed).
2. **One-page paper design** and objective graph.
3. **Layout spec, lint, drawing.**
4. **Greybox** with zones coloured.
5. **Pretend playtest**: walk it while someone reads objectives aloud.
6. **Debug-text playtest**: objectives as floating text and timers, no art, no animation.
7. **One objective prefab scripted properly**, then placed at its candidate locations.
8. **Patrols or spawns**, tuned on the greybox.
9. **Remaining objectives and randomization**, in priority order.
10. **Art and lighting** (see the environment-design skill), keeping the "you can go here" marks consistent.
11. **Polish**: timers, reminders, waypoints, difficulty changes.

Reuse is normal practice. Delivery Charge's designer describes deliberately building a heist out of mechanics the game already had, arranged freshly, and saving new work for what the level needed most. The first Payday game's levels were laid out in SketchUp by a team of eight.

## What the systems must do

Confirm these exist before designing around them.

| System | Stealth heist needs | Loud heist needs |
|---|---|---|
| Objectives | A graph with parallel and branching steps; timed interactions that can be interrupted | The same, plus a switch to the loud branch at any moment |
| Detection | Sight with a build-up, a search state, a kill or pager budget | An alarm trigger |
| Guards | Patrol routes with stops, investigation of noises and changes | A different combat behaviour after the alarm |
| Cameras or equivalent | Detection, a way to disable or loop | - |
| Civilians | Ignore unmasked players in public, panic at crimes, can be controlled | Hostage trading |
| Enemies | - | Wave director, spawn points, several unit types, pathing for crowds |
| Loot | Carry state, drop and throw, secure points | The same under fire |
| Randomization | Seeded choice per group, synced to all players, with debug overrides | The same |
| Feedback | Current zone and suspicion, what teammates have found | Wave state, objective timers, downed teammates |

## Small-team scope

A complete heist that two people can build:

- **Mode**: stealth only, or loud only.
- **Place**: one building, an outer safe zone with an overlook, two rings of security. Ten to fourteen rooms.
- **Objectives**: four to six, two of them parallel, one timed action at the take.
- **Randomization**: three or four groups (take location or door type, key item, cameras, exit).
- **Entries and exits**: three ways in, two ways out.
- **Stealth cast**: six to ten guards on short loops, a handful of cameras, a few civilians.
- **Or loud cast**: two or three enemy types, three or four spawn points, one hold room.
- **Length**: ten minutes first run, five practised.

Cut objectives before cutting randomization. A short heist that plays differently each time outlasts a long one that does not.

## Solo, sequential and asynchronous variants

The co-op structure adapts to games where one player handles the whole crew, plays roles one after another, or cooperates with recordings of their own earlier attempts:

- Each crew role becomes a **lane**: its own route and objectives through the same building.
- Lanes **cross**: one role's action (a door held, a camera looped, a guard distracted) is another role's opportunity. Lay the level out so those crossings happen in shared spaces at recognisable moments.
- Timing replaces communication. Give every lane clear clocks and landmarks so the player can line actions up from memory.
- Randomization may need to be reduced or fixed per attempt, since the player is building one plan across several passes.
- Keep each lane short. A lane that takes ninety seconds can be retried happily; one that takes ten minutes cannot.
- The final combined run is the payoff. Stage the crossings where they will look good together.

## Unreal Engine staging

General UE5 practice; confirm details against the engine version in use.

- **Objective prefabs**: a Blueprint actor (or a level instance for larger pieces) per point of interest, containing its mesh, interaction, timer, audio and state. Place one at every candidate location and enable the chosen one, or move a single instance. This is the direct equivalent of the Payday prefab method.
- **Randomization**: choose with a seeded random stream on the server at the start of the level, store the choices in replicated state, and have every prefab read its state from there. Add console commands or a debug menu to force a seed and each group's outcome.
- **Variants of whole areas**: data layers or streamed sublevels can swap a room's contents per run.
- **Patrols**: spline or waypoint routes with per-stop wait times and facing, run by a behaviour tree or state tree. Draw the routes in the editor so crossings can be seen from above.
- **Perception**: the AI perception component for sight and hearing; add a suspicion value on top for the build-up.
- **Loud**: a director actor that owns the wave state, a set of spawn points with visibility checks, and navigation tested with the mesh displayed. Enemy counts make this a performance problem as much as a design one, so measure early.
- **Zones**: tagged volumes for public, private and secure, matching the layout spec.
- **Layout to greybox**: `scripts/layout_tool.py unreal layout.json blockout.py` writes an editor Python script that places floors by zone and walls with door gaps. It has been checked as valid Python and has not been run in an editor by the skill's author, so expect to adjust it on first use.
- **Multiplayer testing**: test with real latency and with a late joiner. A player arriving mid-heist must receive the randomized state and the current objective.

## Playtest questions for this genre

- Did the crew stop and plan at the start? Was there somewhere to do it?
- How long before all four players had something to do?
- Where did anyone wait, and for how long?
- When stealth broke, did they know what to do next within a few seconds?
- Which route did the loot take? Did anyone use a shortcut?
- On the second run, what did they notice had changed?
- Did the practised run take about what was predicted?
