---
name: coop-heist-level-design
description: Designs Payday-style heist levels - objective-driven robberies for a crew that can be played quiet, loud, or quiet until it goes wrong, and stay fresh on the fiftieth run. Covers the heist fantasy, onion layouts, objective flow with stealth and loud branches, crew roles and parallel objectives, controlled randomization of loot, keys, cameras, vault types and escapes, guard patrols and cameras, assault waves and special enemies, drill-and-defend positions, loot hauling routes, getaways and difficulty scaling. Use this whenever the user wants a level like Payday, Payday 2 or Payday 3, GTA Online heists, Den of Wolves, Crime Boss or Monaco; mentions a heist, bank job, vault, robbery, casing, drill, going loud, assault waves, pagers, loot bags, escape van or crew roles; wants a replayable co-op mission; or asks why a heist plays the same every time, turns into a waiting game, or falls apart when stealth breaks. Use with level-design for general process and environment-design for the art pass.
---

# Co-op heist level design

A Payday heist is a short, objective-driven level for a small crew that supports two different games in one space: a stealth puzzle that can be solved cleanly, and a siege that begins when it is not. It is replayed dozens of times, so the level is built to vary: where the keycard is, which vault door, which cameras, which way out.

This skill organises what Overkill and Starbreeze designers have said publicly about building these levels into a process. `references/sources.md` says which statements are theirs and which are working heuristics added here.

## Decide the mode first

Before drawing anything, choose one. Everything else depends on it.

| Mode | What it is | Cost | Choose when |
|---|---|---|---|
| **Stealth only** | Detection ends or fails the heist | Lowest. Small spaces are fine because no army has to fit in them | Short schedule; strong stealth systems |
| **Loud only** | Combat from the start or after a brief setup | Medium. Needs enemy routes, spawns and cover everywhere | Strong combat AI; weak stealth systems |
| **Mixed** | Starts quiet; breaking stealth switches to the loud game | Highest. A Starbreeze director describes it as building two games at once, more so if the two have different objectives | The team can afford two objective flows, two AI behaviours and twice the voice lines |

The Payday 2 level Murky Station was built by two people in six weeks as stealth only, precisely because that decision let them concentrate on movement options, patrols and objective placement. For a small team or a jam, pick one mode and do it well; a thin version of both is worse than a good version of one.

## Process

### 1. Fantasy and location

Start from a location or a heist moment worth having: lifting the goods under the noses of the police, the vault under the bank, the armoured convoy on a bridge. Films and television are fair sources for mood. Name the feeling in a sentence, and the take in a word.

Keep the main objective simple enough to explain in one breath (get in, find the thing, get it out). In a drop-in multiplayer game players join mid-run and must understand at once. Put the complexity in the choices around the objective.

### 2. Paper design

One page: overview, objective list, layout sketch, the story in three lines. Then set the length. Murky Station aimed for ten to fifteen minutes, split into sub-goals of about two minutes each. Expect practised crews to finish in half to two-thirds of the first-run time, and design the content for the practised run.

See `references/heist-structure.md`.

### 3. Objective flow

Write the objectives as a graph, with a column for stealth and one for loud if the heist is mixed.

- **Parallel where possible.** Four players should be able to split up: two searching for keys, one hacking, one on overwatch. Every player needs a way to contribute to the main goal.
- **Branch on the moment stealth breaks.** The later the alarm, the more of the quiet progress should carry over.
- **Give each role a lane.** If the game has roles (hacker, safecracker, driver, inside man), give each a strand of objectives that feeds the others.

### 4. Act it out before scripting

Heists are mostly hand-scripted, so scripting the wrong thing is expensive. The Payday 2 team walked a bare blockout while a designer played the mission contact, calling out objectives; the others pretended to hack, wait and spot guards. It looks ridiculous and it exposes bad objective placement and dull escape points before any logic exists.

### 5. Layout

- **Onion.** Rings of rising security around the take: a safe outer ring where the crew arrives and observes, a perimeter, the building, the secure core. Each ring crossed is a sub-objective. Too many rings and players lose the thread; too few and it feels trivial.
- **An overlook at the start.** A spawn with a view of the site lets the crew read patrols and agree a plan, and gives a spotter a job.
- **A visible edge to the safe zone.** A fence or a kerb that says: guards do not come past here.
- **Many routes.** Through, over, under. Murky Station let players crawl under train cars and added a vent network, and its designer credits those two additions for much of the map's success. Stealth-only spaces can be tight; loud spaces must be reachable by the enemy from several sides.
- **A consistent "you can go here" mark.** Murky used yellow caution tape and a dim red light on everything that could be crawled into, then reused it across the level.
- **Loot routes.** The haul from the take to the exit is half the heist. Add openable windows, doors that open only from inside, and a drop point part-way.

Write the layout as a spec and check it:

```bash
python scripts/layout_tool.py lint layout.json --profile heist
python scripts/layout_tool.py svg layout.json layout.svg
```

Schema and checks are in `references/layout-tool.md`; `assets/example-heist.json` is a worked example. The heist profile checks for independent routes to the take, chokepoints, at least two exits, loot carry times and the number of random configurations.

### 6. Randomization

Randomization is a pillar of the series, and the rule is that it must change how the heist is played. Swapping the cups on the desks changes nothing. Moving the vault changes everything. List each objective's possible variation, rank the list, and build the top few well. See `references/randomization.md`.

### 7. Guards, cameras and civilians

Stealth should be a puzzle and never a waiting game. Short patrol loops with several stops, limited overlap between guards, and no place where dealing with one guard exposes the crew to the next. See `references/guards-cameras-civilians.md` and `references/stealth-space.md`.

### 8. Loud: assaults, holds and the escape

Plan where the crew will stand while the drill runs, where the enemy comes from, how specials break up lazy tactics, and how the pressure rises and falls in waves. Then plan the way out. See `references/assault-and-escape.md`.

### 9. Polish

Late in production the flow is locked and the work is tuning: drill and hack timers, spawner rates, objective reminders, waypoints, payouts, and how each difficulty changes the level.

## Output

For a design request, produce a heist design document from `assets/heist-design-doc-template.md`. At minimum:

1. Mode decision and why.
2. Fantasy, take, target length (first run and practised).
3. Objective flow, with stealth and loud columns where mixed.
4. The layout spec, lint result and drawing, with the onion rings named.
5. The randomization table, ranked.
6. Patrol and camera plan, or assault and hold plan, or both.
7. Loot routes and escapes.
8. Difficulty scaling.
9. Playtest questions.

When asked to review a heist, check in this order: is the mode decision honest, can four players all be busy, what actually changes between runs, where does the crew wait, and what happens in the thirty seconds after stealth breaks.

## Reference files

- `references/heist-structure.md` - fantasy, beats of a heist, objective graphs, crew roles, timing, the pretend playtest
- `references/stealth-and-loud.md` - what each mode needs from the level, transitions, security zones, phases
- `references/randomization.md` - what to randomize, priorities, prefab approach, placement rules, testing
- `references/guards-cameras-civilians.md` - patrols, stacking, chain reactions, cameras and substitutes, civilians
- `references/assault-and-escape.md` - wave rhythm, specials, hold positions, spawns, hostages, getaways, difficulty
- `references/building-it.md` - scope for small teams, solo and asynchronous variants, Unreal Engine staging
- `references/stealth-space.md` - room-scale stealth theory
- `references/layout-tool.md` - layout spec schema and lint checks
- `references/sources.md` - who said what
