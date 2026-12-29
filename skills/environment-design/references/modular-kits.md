# Modular kits

A modular kit is a set of meshes built to snap together on a grid: walls, floors, corners, doorways. Kits suit buildings and anything with regular repetition, and suit rocks and trees poorly. The approach below follows Joel Burgess's talks on Skyrim and Fallout 4 as summarised by The Level Design Book, plus practice described by environment artists.

Designing a good kit is hard. If the team has not used several kits made by others, start with an existing one and learn where it frustrates.

## 1. Plan

- **Is a kit the right tool?** Kits pay off when many spaces must be built from limited art. One unique room does not need one.
- **Rank the pieces.** Decide which pieces matter most and make those first. A kit is rarely finished; the important part should be.
- **Choose granularity.** Chunky pieces (a whole wall bay) build fast and customise poorly. Fine pieces (half-walls, trims) customise well and build slowly. Ask the people who will use the kit.
- **Take the dimensions from the metrics sheet.** Wall height, door size and grid step were decided in the blockout; the kit obeys them.

## 2. Block out the kit

Grey pieces first, no variants. Typical set:

- floor, ceiling, wall
- doorway (single, double), window
- inner corner, outer corner
- stairs, ramp
- "glue": pillars, beams, trims and caps that cover seams and odd joins
- for caves and tunnels: arches, flanges, shells

Give every piece a **footprint**, a bounding box it never leaves, in whole multiples of the grid step, with the pivot in a consistent place (a floor corner or the centre of the base). A piece that pokes out of its footprint will collide with its neighbours somewhere.

Agree a **naming pattern** before the second piece exists, for example `kit_type_variant_size` (`bank_wall_window_4m`). Designers find pieces by name.

## 3. Stress test

Do not stop at the case the kit was drawn for.

- **Loopback test**: build a corridor that turns four corners and meets itself. If it does not close, the footprint or pivot is wrong.
- **Stack test**: build two floors. Floors need thickness; a paper-thin floor will not stack with walls.
- **Gap test**: join pieces at an odd angle or offset. Is there enough glue to cover it?
- **Collision test**: walk the character along every wall and through every door. Getting stuck is the most common kit bug.

Build a small test level with the kit and play in it. The kit is validated by use.

## 4. Art pass and variants

Only when the grey kit passes the tests:

- Texture variants are cheap, because the geometry does not need re-testing: clean, dirty, damaged, a different paint colour.
- Geometry variants (broken, boarded up, with a pipe) cost more. Make a few and reuse them rotated and mirrored.
- Use tiling materials and **trim sheets** for most surfaces, so texture memory is shared across the kit. Save unique textures for hero props.
- Keep **texel density** consistent across the kit so nothing looks blurrier than its neighbour.
- If the pipeline allows swapping a grey module for its art version in place, the whole level upgrades in one step.

## Hiding the repetition

A kit makes spaces that look assembled unless the assembly is disguised.

- Cover part of a module with something else: a pipe, a plant, a poster, a cabinet.
- Decals, vertex-painted blends and world-space overlays break up identical surfaces.
- Rotate, mirror and use pieces for unintended jobs.
- Vary the lighting bay to bay.
- Break the grid on purpose now and then, and cover the join with a pillar, crate or rock.
- Add one non-modular hero piece per area. The eye forgives the walls if it has something particular to look at.

## Off-grid joins

Real places are not all at ninety degrees, and sometimes play needs an odd angle. Let the modules intersect, line them up as well as possible, and put an object over the mess. That is what glue pieces are for.

## A kit budget for a small team

Around twenty to thirty pieces is enough for a believable interior:

- 2 floors, 1 ceiling
- 4 walls (plain, window, door, double door)
- 2 corners, 1 pillar
- 1 stair, 1 railing
- 4 to 6 trims and caps
- 6 to 10 props that define the place (counter, desk, shelving, lights, signage)
- 1 hero piece

Spend whatever time is left on lighting.
