---
name: level-design
description: Designs, plans, critiques and blocks out video game levels with a working level designer's process - experience goals, pacing beats, parti and bubble diagrams, a measured layout, metrics, greybox blockout and a playtest plan. Use this whenever the user asks to design a level, map, mission, dungeon, arena, hub or encounter space; wants a layout, floor plan, blockout or greybox; asks why a level feels confusing, too big, empty, boring or badly paced; wants a level design document; asks about flow, critical path, loops, sightlines, wayfinding, landmarks, cover, metrics or scale; or is building a level in Unreal Engine, Unity or Godot. Also use it before writing any code or editor script that places level geometry. For Hitman-style social stealth sandboxes or Payday-style co-op heists, use the dedicated skills alongside this one; for the art pass, lighting and set dressing, use environment-design.
---

# Level design

A level is a place the player uses, and the only proof that it works is someone playing it. Everything before that point (briefs, beat sheets, layout drawings) exists to find mistakes while they are still cheap, so keep the paperwork short and get to a playable greybox quickly. The process below follows The Level Design Book's order of work and the practice described by shipped level designers; `references/sources.md` lists where each idea comes from and marks the parts that are working heuristics.

## Before designing anything

A level is designed around what the player can do, so establish these first. Read them from the project if there is one; ask only for what is missing, and ask once.

- **Verbs and camera.** What the player does (walk, sneak, shoot, climb, carry, hack) and how they see it (first person, third person, top-down). A top-down camera hides ceilings and makes verticality hard to read; first person makes scale errors obvious.
- **Player metrics.** Capsule size, walk and run speed, step height, jump height and distance, crouch height. These are facts measured in the engine, not guesses.
- **The job of this level.** Where it sits in the game, what it must teach or pay off, and how long it should take.
- **Team and time.** One person for a weekend and five people for a year are different levels. See "Scope to the team" below.
- **What already exists.** Mechanics that work, AI that works, an asset kit. Design for the game that exists today.

## The order of work

Do the passes in this order. Each one is cheap to change until the next begins, which is the whole reason for the order.

| Pass | What it produces | Detail |
|---|---|---|
| 1. Pre-production | Experience goals, pillars, research, a beat sheet | `references/pacing.md` |
| 2. Layout | Parti thumbnails, bubble diagram, floor plan with gameplay markup | `references/layout-and-flow.md` |
| 3. Metrics | A metrics sheet and a metrics test map | `references/metrics.md` |
| 4. Blockout | A walkable greybox, playtested and rebuilt several times | `references/blockout-unreal.md` |
| 5. Scripting | Doors, triggers, objectives, encounters | (project specific) |
| 6. Lighting | Global, wayfinding, gameplay, then mood lights | environment-design skill |
| 7. Environment art | Kit, props, set dressing | environment-design skill |

Beginners rush to pass 7 because it is the fun part. A level that does not play well as grey boxes will not be rescued by art, and art is the expensive thing to throw away.

### 1. Pre-production

Write one or two **experience goals**: what the player should learn, feel or do here. Specific goals are easier to design for ("escape a guard dog through a kitchen in under two minutes") than abstract ones ("feel tense").

Do **research** before drawing. Collect plans, photos and street-level imagery of real places of the same type. Real buildings give you believable room adjacency for free (kitchens beside loading docks, managers' offices overlooking the floor), and players use that knowledge to navigate. Do not copy real dimensions: game spaces are wider, taller and much shorter in travel distance than the real thing.

Break the goal into **beats** and write a beat sheet. Mark intensity for each beat and check that highs alternate with rests, that the level starts quietly, and that there is at least one set piece worth remembering. For nonlinear levels, pace by zones rather than by sequence.

### 2. Layout

Work from loose to tight, and throw drawings away freely:

1. **Parti**: several tiny sketches of the one big idea of the layout, each with a name ("ring around a courtyard", "tower with a spiral", "two halves split by a river"). If it cannot be named, it is not an idea yet.
2. **Bubble diagram**: one bubble per area, sized by importance, with arrows for connections. This settles proportion and adjacency. Draw at least three arrangements.
3. **Floor plan**: big boxy shapes on a grid, about nine in ten corners at ninety degrees, walls and doors only.
4. **Gameplay markup**: critical path, spawn, objectives, landmarks, named areas. Name areas from the start; the team will need the names.

Express the floor plan as a layout spec (JSON) so that it can be checked and drawn mechanically:

```bash
python scripts/layout_tool.py lint layout.json            # structure problems
python scripts/layout_tool.py svg layout.json layout.svg  # top-down drawing by floor
python scripts/layout_tool.py unreal layout.json blockout.py  # greybox script for the Unreal editor
```

The schema and every check are described in `references/layout-tool.md`; `assets/example-sandbox.json` and `assets/example-heist.json` are worked examples. Run `lint` before presenting a layout and fix or explain every warning. A clean lint means the structure is sound, and nothing more than that.

### 3. Metrics

Fill in a metrics sheet (`references/metrics.md` has the common engine numbers and a blank sheet). Then build a small metrics test map: corridors of several widths, doors, stairs, ramps, gaps and cover heights with a gridded world-aligned material, and walk around in it with the real character. Decide building metrics (door, corridor, ceiling, cover) there, once, and reuse them everywhere.

### 4. Blockout

Build it rough, with a scale figure in every room, and walk it with gravity and collision on after every few rooms. Flying through in the editor camera does not count. Expect the first version to fail: too big, too confusing, doors too narrow. Rebuilding is the point of the pass. `references/blockout-unreal.md` covers the Unreal workflow, including running the generated script.

### Playtest plan

End every design with a playtest plan, because the design is a hypothesis:

- Three to five questions the test must answer (Do players find the side entrance unaided? How long before they see the objective?).
- What to watch: where people stop, where they look, where they turn back, how long each beat takes.
- What will change depending on the answer.

Watch silently, and prefer people who have not seen the level. When a designer explains the level to a tester, the test is void.

## Principles that survive most projects

- **Loops over dead ends.** A room with two exits offers a decision; a room with one offers a backtrack. Dead ends are acceptable for small rewards, toilets and closets.
- **Show the goal before the route.** Let players see where they are going (a vista, a window, a landmark) before they have to work out how to get there.
- **Wayfind with the mildest tool that works.** Start with architecture and composition, add light and colour, and reach for signs, breadcrumbs and markers only when playtests show the milder tools failing. `references/wayfinding.md` ranks the tools by how many players notice them.
- **Everything is information.** A wall says "go around"; stairs promise another floor. Check that what the geometry promises is true.
- **Contrast makes moments.** A low dark corridor before a tall bright hall; a quiet room before a fight. Sameness reads as length.
- **Compress distance, keep landmarks.** Game spaces feel right at a fraction of real size. If it feels long, it is too long.
- **Recoverable failure.** Give a player who makes a mistake somewhere to run, hide or regroup, so that one error does not end the attempt.

For stealth spaces specifically, see `references/stealth-space.md`.

## Reviewing an existing level

Ask for a top-down capture or the layout, the intended experience, and what playtesters did. Diagnose from behaviour:

| What players do | Likely cause | First thing to try |
|---|---|---|
| Wander, then ask where to go | No visible goal; weak landmarks; lit exits missing | Add a sightline to the goal from the entrance; light the exit |
| Call it too big or empty | Real-world scale; travel with no decisions | Cut rooms, shorten corridors, pull landmarks closer |
| Miss the interesting route | It looks like set dressing | Repeat a visual vocabulary for "you can go here" and teach it early |
| Die or fail in one spot repeatedly | No recovery space; information arrives too late | Add cover or a retreat; reveal the threat earlier |
| Rush through without noticing things | No reason to slow down; pacing has no rests | Add a beat that needs observation; break the sightline to the exit |
| Take the same route every time | One route dominates on time and risk | Make routes trade time against risk; add a second entrance |

Give the diagnosis, the cheapest test of it, and only then a redesign.

## Scope to the team

Solo or jam: one experience goal, one set piece, five to eight rooms, greybox with a prototyping kit, lighting pass, minimal art. Small team: add a beat sheet, a shared metrics sheet and named areas, because other people have to work in the level. Larger team: formalise the layout review and the blockout sign-off before art begins.

Cut rooms before cutting iteration. A small level played and rebuilt five times beats a large one built once.

## Output

For a design request, deliver in this order and stop when the user has what they need:

1. A level brief (use `assets/level-brief-template.md`).
2. The layout spec, its lint result and the rendered drawing.
3. A blockout build list, in the order to build and test.
4. The playtest plan.

Say plainly which numbers are measured, which are conventions and which are guesses to be tested.

## Reference files

- `references/pacing.md` - beats, set pieces, teach-test-twist, intensity, nonlinear pacing
- `references/layout-and-flow.md` - parti, bubble diagrams, common layout patterns, loops, verticality
- `references/metrics.md` - engine default sizes, building metrics, metrics test map, blank sheet
- `references/wayfinding.md` - the tools for orienting players, ranked from subtle to direct
- `references/stealth-space.md` - designing rooms for stealth: safe and exposed elements, recovery spaces
- `references/blockout-unreal.md` - greyboxing in Unreal Engine 5 and running the generated script
- `references/layout-tool.md` - layout spec schema and what each lint check means
- `references/sources.md` - where this material comes from
