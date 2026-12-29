# Lighting for environments

Lighting gives a scene depth, sets its mood and tells the player what matters. A poorly lit space looks flat and unfinished however good its assets are. Do a lighting pass early, soon after the blockout plays well and before the main art pass.

## What game lighting is

Real light is one physical system. Game lighting is several separate systems that imitate it: light sources, shadows, materials, reflections, post-processing and (sometimes) baked data. You choose which parts each light uses. A light may cast no shadow, or exist only to brighten one wall. That freedom is the craft: use only what the picture needs.

Real lighting design aims for comfort and safety. Game lighting aims for drama, clarity and plausibility, in a place the player visits briefly.

## Sources

| | Affects everything | Affects nearby things |
|---|---|---|
| Shines in all directions | Ambient / sky light | Point light |
| Shines in one direction | Directional light (sun, moon) | Spotlight |

Area, tube and emissive-surface lights are variations of these.

- **Static** lights can be baked: cheap at runtime, slow to iterate, fixed.
- **Dynamic** lights can change and move: flexible, and each one costs performance.
- A **fixture** is the visible lamp, window or fire. A **light source** is the invisible engine object that emits. A **motivated light** has a plausible fixture. One fixture often needs several sources to look right (a key from the window, a soft fill for the bounce, an accent on the far wall).

## Two ways to think about placement

**Three-point lighting** (from film and photography): a key light as the main source, a fill to soften shadows, a rim to separate the subject from the background. Useful for a fixed view, a character, a hero prop, or a set-piece entrance. Limited for free-roaming spaces because the camera can be anywhere.

**Area strategies** (from architecture): think about what each light is for in the space.

1. A focal point: one thing lit.
2. A focal frame: a lit surround that draws the eye to what it frames.
3. A path: lights in sequence that imply a route.
4. An area: even coverage that defines a zone.
5. An area with a focal point.
6. An area with a path through it.

Most rooms are an area with a path, and a focal point at the thing that matters.

## The four passes

1. **Global.** Sun or moon direction, sky, ambient level, fog and atmosphere. Choose the sun angle for the composition: long shadows give shape, noon light flattens. If the engine has real-time global illumination, one directional light and a sky may carry a surprising amount.
2. **Wayfinding.** Light every entrance and exit on the main route so it is visible from where the player approaches. Build a hierarchy: the main exit gets the strongest, most deliberate light, side routes get less, and decoration stays dim.
3. **Gameplay.** Put light behind where enemies appear so they read as silhouettes. Light interactive objects and puzzle elements. Show the flank route. Leave dark what should be hidden.
4. **Mood and detail.** Colour contrast between warm and cool, practical lamps, small accents, volumetric shafts. Keep it short. Tuning for hours tends to undo the clarity of passes two and three.

## Light as composition

- **Contrast draws the eye.** The brightest, most saturated or most different thing in view is what players look at. Make sure it is the thing they should look at.
- **Large shadow areas simplify.** Leaving parts of a busy scene in shadow gives a cleaner read.
- **Contrast between spaces builds moments.** A dark, monochrome corridor before a bright, colourful courtyard makes the reveal land.
- **Divide a room with light.** Cool wash on one wall, warm pool at the counter, dim corner: three sub-areas in one room, with no walls added.
- **A dark doorway says "not the main way".** Use that deliberately.

## Colour and exposure

- Pick a key colour temperature and an opposing fill (warm sun and cool sky; cool moon and warm lamps). Two temperatures give depth; one gives mud.
- Keep saturated light for accents and signals.
- Auto-exposure will quietly cancel lighting decisions by brightening dark rooms. Lock or clamp exposure while lighting, then decide how much adaptation the game should have.
- Albedo textures that are too dark kill bounce light: shadows stay black whatever the lights do. Base textures usually belong in the mid-to-upper brightness range.

## For stealth, heist and social levels

- Light tells the player how exposed they are. If darkness hides the player, light and dark areas must be unmistakable. If disguise or crowds hide the player, light serves reading the space, and darkness mostly marks "backstage".
- Use the same lighting convention for security everywhere: a particular colour at restricted doors, a particular fixture over cameras.
- Night levels let a small team hide low-detail assets and reuse them in ways daylight would expose.
- When the alarm goes, change the lighting. Emergency lights, strobes or a colour shift announce the new phase faster than any interface element.

## Common faults

| Fault | Usual cause | Fix |
|---|---|---|
| Flat, no depth | One light direction; no value separation between floor and walls | Add a second temperature; darken or lighten the floor relative to walls |
| Player misses the exit | Exit no brighter than its surroundings | Light it from the approach side; dim what competes |
| Enemies hard to see | Lit from the front against a busy background | Backlight; simplify or darken the background |
| Everything glows | Too many lights at similar strength | Establish a hierarchy; delete half |
| Lights with no source | Unmotivated fills placed for convenience | Add a fixture, or hide the light's effect better |
| Noisy shadows | Many small props each casting hard shadows | Cluster props; soften or disable shadows on minor lights |
| Slow frame rate | Too many dynamic shadow-casting lights overlapping | Reduce radius, disable shadows on fills, bake where possible |
