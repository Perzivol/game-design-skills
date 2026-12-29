# Layout spec and layout_tool.py

A layout spec is a JSON file that describes a floor plan as rectangular rooms joined by links. It is precise enough to check and draw, and loose enough to rewrite in a minute.

```bash
python scripts/layout_tool.py lint   layout.json --profile generic|sandbox|heist
python scripts/layout_tool.py svg    layout.json layout.svg
python scripts/layout_tool.py unreal layout.json blockout.py
```

Standard library only. `lint` exits non-zero when there are errors.

## Schema

```json
{
  "name": "Harbor Street Savings",
  "player_speed": 4.5,
  "carry_speed_factor": 0.6,
  "floor_height": 4.0,
  "rooms": [
    {"id": "lobby", "label": "Lobby", "x": 8, "y": 6, "w": 16, "h": 10,
     "floor": 0, "zone": "public", "tier": 0, "grants": null, "tags": ["spawn"]}
  ],
  "links": [
    {"a": "lobby", "b": "tellers", "type": "door", "tier": 1, "hidden": false}
  ],
  "random": [
    {"name": "keycard", "slots": ["manager", "back_office", "break_room"], "pick": 1},
    {"name": "camera_layout", "variants": 4}
  ]
}
```

All distances are metres. `x` and `y` are the room's corner, `w` and `h` its size.

**Top level**

- `player_speed` (m/s, default 4.5): used for travel times.
- `carry_speed_factor` (default 0.6): speed multiplier while carrying loot, used by the heist profile.
- `floor_height` (default 4.0): metres between floors.

**Rooms**

- `id`, `x`, `y`, `w`, `h`: required.
- `floor`: integer storey, default 0. Negative for basements.
- `zone`: how the space treats the player. One of `safe`, `public`, `public_purpose`, `public_rule`, `private`, `professional`, `secure`, `personal`, or `unzoned`. The first four are free to walk; the rest are trespassing of rising seriousness.
- `tier`: access level needed to be there without trouble. 0 means anyone.
- `grants`: an access tier that can be obtained in this room (a disguise, a keycard). A number or a list.
- `tags`: `spawn`, `objective`, `exit`, and `dead_end_ok` to silence the dead-end warning for a closet or toilet.

**Links**

- `a`, `b`: room ids.
- `type`: `door` (default), `opening` (a wide gap), `stairs`, `ladder`, `vent`, `path`. Doors and openings need the two rooms to share a wall; the others do not.
- `hidden`: true for a shortcut a first-time player is unlikely to find (a window, a pipe, a breakable wall).
- `tier`: access needed to use the link.
- `oneway`: true if it can only be used from `a` to `b`.
- `width`, `at`: door width in metres and its position along the shared wall; defaults are 1.2 m and the middle.

**Random groups** (for replayable levels)

- `slots` and `pick`: the thing appears in `pick` of the listed rooms each run.
- `variants`: a plain count for randomness that has no location (a door type, a camera set).

`spawns`, `objectives` and `exits` may also be given as top-level lists of room ids instead of tags.

## What lint checks

| Check | Level | Meaning |
|---|---|---|
| Unknown ids, missing fields, unreachable rooms, no route to an objective | ERROR | The spec is broken |
| Overlapping rooms on one floor | WARN | Usually a typo in coordinates |
| A door between rooms that share no wall | WARN | Add a corridor room or change the link type |
| Dead end | WARN | One way in and out. Add an exit or tag `dead_end_ok` |
| Loop count | INFO, WARN at zero | A layout with no loops is a tree |
| Shortest route, obvious route, shortcut saving | INFO | Travel distance and time from each spawn to each objective, with and without hidden links |
| No shortcut shortens the obvious route | WARN (sandbox) | Nothing for a returning player to master |
| Routes that share no link | WARN below 2 (sandbox, heist) | One blocked door would stall the level |
| Chokepoint rooms | WARN (sandbox, heist) | Every route passes through this room |
| Floor area by zone | INFO | The balance of free and restricted space |
| Free-to-walk share under 30% | WARN (sandbox) | Nowhere to observe and plan from |
| High-security rooms joined directly | INFO | Check for a recovery space nearby |
| Access ladder | INFO / WARN | Where each tier's access is found and how much trespassing it takes to get; warns if a tier has no source or the top tier is handed over at the start |
| Exits and loot runs | WARN / INFO (heist) | Fewer than two exits; carry time from each objective to each exit |
| Random groups | INFO / WARN | Outcomes per group, total configurations, groups that are not really random |

## Reading the results

- Distances are measured between room centres in straight lines at full speed. Real routes are longer. Use them to compare routes, not to promise times.
- A warning is a question to answer, not an order. A deliberate dead end or a deliberate chokepoint is fine if you can say why it is there.
- The tool knows nothing about sightlines, cover, guard placement, or whether the level is any fun. Those need a blockout and a playtest.

## Profiles

- `generic`: structure only.
- `sandbox`: social stealth and assassination sandboxes. Expects free space to plan from, several independent routes, hidden shortcuts and an access ladder.
- `heist`: co-op heists. Expects two or more exits, independent routes to the objective, loot carry times and random groups.
