# Metrics

Metrics are the measurements that make a level feel consistent. There are two kinds:

- **Player metrics** are facts measured in the engine: capsule size, speeds, step height, jump height and distance. Never guess them.
- **Building metrics** are conventions the designer chooses: how wide a normal corridor is, how tall cover is. Choose them once and reuse them.

Numbers help decisions; they do not make a level good. Treat every figure below as a starting point to test by walking around.

## Game scale is not real scale

Characters move far faster than people, and collision capsules are fatter than bodies. Copy a real floor plan at true size and it will feel cramped in the doorways and endless in the corridors. Build so that it feels right at the player's scale: wider openings, taller rooms, much shorter travel. Internal consistency matters more than realism.

## Common starting numbers

From The Level Design Book's metrics page. Check them against the project before relying on them.

| Engine | Units | Player box (w x h) | Eye height | Interior wall (thick x high) | Min corridor | Door (w x h) | Step (rise x run) |
|---|---|---|---|---|---|---|---|
| Unreal | cm | 60 x 176 | 152 | 20 x 300 | 150 | 110 x 220 | 15 x 25 |
| Unity | m | 1.0 x 1.8 (or 2.0) | 1.5 - 1.7 | 0.1 x 3.0 | 2.0 | 1.25 x 2.5 | 0.1 x 0.15 |
| Real life (US) | in | 20 x 69 | 66 | 6 x 96 | 48 | 36 x 80 | 7 x 11 |

Rules of thumb from the same source:

- A corridor should be at least twice the player's width, and that will still feel narrow.
- Doors are narrower than the corridors they open onto, leaving room for a frame.
- Stairs sit at about 30 to 35 degrees, with a landing every 12 to 16 steps. Longer flights read as industrial or monumental.
- Blockout walls are about 1.5 to 2 times the height of the scale figure.
- Set the blockout grid from the player's width (Unreal: 50 or 100 units).

In Unreal, read the real values from the character: the capsule radius and half-height on the Character, and Max Walk Speed, Max Step Height, Walkable Floor Angle and Jump Z Velocity on its Character Movement component. Template projects change these from the engine defaults, so look rather than assume.

## Deviate on purpose

Break the conventions where the experience calls for it (steep stairs to feel precarious, a huge door to feel small) and only after enough ordinary spaces to make the exception register.

## Metrics test map

Build a developer-only map and walk it with the real character:

1. Corridors at several widths, including the one you think is "normal".
2. Doors at several sizes.
3. Stairs and ramps at several slopes.
4. Gaps and ledges at jump distance and just beyond.
5. Cover at crouch height and standing height.
6. A long straight to time walking and running over a known distance.

Use a gridded, world-aligned material so the squares stay the same size however a box is scaled. Flat colours hide scale; detailed textures distract.

## Derived metrics worth writing down

- **Travel**: seconds from spawn to the first decision, and to the objective. If it feels long, it is too long.
- **Combat**: what close, medium and long range mean in units; cover height; engagement distance.
- **Stealth**: detection range and cone of each observer, how long a guard takes to notice, how far a noise carries, how long a body stays undiscovered on a patrol route.
- **Co-op**: how long a carried object takes across the level; how far apart two players can be and still help each other.
- **Pacing**: target minutes for the level on a first run and on a practised run. Practised players often take half the time or less, so design the first run and check the tenth.
- **Performance**: how much can be on screen; how large a streamed chunk is.

## Perception changes scale

Camera height, field of view, sound and nearby reference objects all change how fast and how large a space feels. Fix the camera height and field of view before judging scale; a later change makes every room feel different.

## Blank metrics sheet

```
PLAYER (measured in engine)
  Capsule width / height:
  Eye height:
  Crouch height:
  Walk / run / sprint speed:
  Max step height / max slope:
  Jump height / distance (standing, running):
  Carry speed (if any):

BUILDING (chosen, then fixed)
  Grid size:
  Wall height / thickness:
  Standard corridor / narrow / wide:
  Door (w x h) / double door:
  Step rise x run:
  Low cover / high cover:
  Window sill / vault height:

GAMEPLAY (derived, tested)
  Target first-run minutes / practised minutes:
  Spawn to objective, seconds:
  Detection range / cone (per observer type):
  Close / medium / long range:
```
