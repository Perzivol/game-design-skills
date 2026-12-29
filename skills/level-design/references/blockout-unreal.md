# Blockout in Unreal Engine 5

A blockout (greybox, blockmesh) is a rough playable draft made of simple shapes. Its purpose is to be played and changed. The engine details below are general UE5 practice; menu names and plugin details move between versions, so confirm against the documentation for the version in use before giving exact click paths.

## Ways to build

- **Primitives**: cubes moved, scaled and stacked. Works anywhere. Leave a gap for a door; use a ramp where stairs will go.
- **Modeling Mode and CubeGrid**: the in-editor modeling tools, with CubeGrid for pushing and pulling blocks on a grid. This has replaced BSP brushes as the usual greybox route in UE5. Meshes made this way are saved as assets (by default in a generated folder) and need collision enabled to be walkable.
- **Modular kit**: snap prefabricated pieces together. Fast once a kit exists. UE5 templates ship a LevelPrototyping folder with grid materials and simple meshes.
- **Landscape sculpting** for terrain and **splines** for roads and rivers. Both are enjoyable enough to distract from design; block the playable route first.

A separate modeling package is a poor place to block out: it cannot run the game, so every test needs an export.

## Setup

- Snap to a grid derived from the player's width: 50 or 100 units.
- Use a world-aligned grid material so squares stay a fixed size on scaled boxes.
- Put a scale figure in every room.
- Give floors a different shade from walls so shapes read at a glance.
- Add a Nav Mesh Bounds Volume around the walkable space as soon as AI is involved, and view the navmesh in the viewport to find gaps AI cannot cross.
- Keep greybox actors in their own Outliner folder (and their own sublevel or level instance on a shared project) so the art pass can replace them piece by piece.

## The loop

1. Sketch a layout, even a scribble.
2. Ground plane, scale figure, walls about 1.5 to 2 times the figure's height.
3. Play it in the editor with the real character, gravity and collision.
4. Change it. Delete rooms, widen doors, split spaces.
5. Repeat.

The commonest problem by far is scale. Too big: delete rooms and compress what remains. Too small: push the outer walls out, then spread the centre. Rebuilding from nothing is allowed.

## Building from a layout spec

`scripts/layout_tool.py unreal layout.json blockout.py` writes a Python script for the Unreal editor. It places:

- one floor slab per room (20 cm thick, top surface at the floor height),
- walls 3 m high and 20 cm thick along room edges, with gaps for every door and opening,
- a marker box for each stairs, ladder, vent or path link, to be replaced by hand.

Actors are labelled, sorted into `Blockout/<level name>/...` Outliner folders by zone, and created inside one undo transaction.

To run it, the Python Editor Script Plugin must be enabled; then use the editor's Execute Python Script command or paste the script into the Python console. If an Unreal MCP server or other editor bridge is connected, the same calls can be sent through it.

Limits to tell the user about:

- The script has been checked for valid Python and sensible geometry output, and has not been run inside an Unreal editor by the skill's author. If a call fails on the installed engine version, read the error and adjust the three editor calls at the top (`spawn_actor_from_class`, `set_static_mesh`, `set_folder_path`); the box list itself is plain data.
- It uses the engine's basic cube. Swap the mesh path for a project greybox mesh if preferred.
- Spec x maps to world X and spec y to world Y, so the result may look mirrored against the drawing depending on the viewport. Rotate the view before concluding anything is wrong.
- Rooms are rectangles. Anything diagonal, curved or split-level is hand work on top.
- Walls have no lintels above doors and no ceilings, which is deliberate: the overview stays readable.

Treat the generated greybox as the first draft to walk through, and expect to move most of it.

## Handing over to art

- Freeze the collision-relevant shapes that playtests have validated, and say which ones are frozen.
- Keep cover heights, door widths and sightline-blocking masses identical through the art pass. A crate that replaces a grey box must block the same view.
- Screenshot the greybox from the key views for paintovers.
- Leave the greybox in a hidden layer so anyone can compare.
