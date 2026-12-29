---
name: environment-design
description: Designs game environments and plans their art pass - setting and mood, art blockout, modular kits, lighting passes, materials and colour, set dressing, hero props, environmental storytelling and readability - so a greybox becomes a believable place without breaking how it plays. Use this whenever the user wants to design, dress, light or art-pass a level or scene; asks for an environment concept, mood, palette or style guide; is planning a modular kit, trim sheets or an asset list; asks how to make a space feel lived-in, atmospheric, grounded or less repetitive; wants environmental storytelling; asks why a scene looks flat, noisy, empty, fake or hard to read; or is building environments in Unreal Engine with Lumen, Nanite, marketplace kits or AI-generated meshes. Use level-design first when the layout and gameplay are not yet settled.
---

# Environment design

Environment design turns a space that plays well into a place worth being in: it decides what the place is, how it is lit, what it is made of and what happened there. The constraint that defines the craft is that the result must still play the way the greybox did. Cover stays cover, the lit door is still the door to take, and enemies still read against the background. `references/sources.md` lists where this material comes from.

## Where this sits

Environment work begins when a blockout has been played and its important shapes are agreed. Starting earlier means decorating rooms that will be deleted. Two exceptions: levels whose whole appeal is looking and listening (walking sims, narrative spaces) need an art-passed slice to judge at all, and levels meant to recreate a real kind of place benefit from reference gathering before the blockout.

If the layout is still moving, use the level-design skill first.

## Plan before placing anything

Answer five questions (from The Level Design Book), in writing, before any asset is made or bought:

1. **Theme.** Where and when is this: location, climate, time of day, era?
2. **Gameplay.** Which parts need emphasis, which must stay simple and clean?
3. **Style.** Realistic or stylised, and which kind of each?
4. **Palette.** Overall colours, mood, kinds of shape.
5. **Production.** What gets done first, what last, what never?

Then gather reference: real photographs of the kind of place, at the time of day, in the weather. Reference of real places beats reference of other games, because other games have already simplified.

Write an **environment brief** (`assets/environment-brief-template.md`) and an **asset list** (`assets/asset-list-template.md`). The asset list is how scope gets controlled: every row has a priority and an estimate, and the bottom rows get cut.

## The passes

Work across the whole space at each level of detail before going deeper anywhere. A scene at fifty percent everywhere can be judged; a scene with one finished corner cannot.

### 1. Art blockout

Replace the designer's boxes with large simple forms that carry the intended look: the real silhouettes of buildings, the big masses, the colour swatches. Stay in primitives and flat colour. This is where composition is settled and where the artist and the level designer negotiate, so keep talking and keep the collision-relevant shapes where playtests put them.

Check the key views: the first sight on entering, the view from each door on the main route, and the view of the objective. A paintover of a greybox screenshot is the cheapest way to try a look.

### 2. Lighting, early

Light before detail. Lighting decides what the player notices, and it is far cheaper to move a light than to rework finished assets that turned out to sit in shadow. Four passes, in order:

1. **Global**: sun or moon, sky, ambient, fog.
2. **Wayfinding**: light the entrances and exits on the main route, most important brightest.
3. **Gameplay**: reveal threats as silhouettes, mark interactive things, show the flanks.
4. **Mood and detail**: accents, colour contrast, practical lamps. Stop early; over-tuning wrecks the earlier passes.

Every light that matters should have a visible source (a lamp, a window, a fire). See `references/lighting.md`.

### 3. Kit and materials

Build or choose a small **modular kit** that snaps on the level's grid, and a handful of tiling materials and trim sheets. Test the kit before making variants: can it loop back on itself, stack into floors, and fill gaps at odd angles? A small kit under good lighting, recombined endlessly, beats a large pile of unique meshes under flat light. See `references/modular-kits.md`.

### 4. Hero pieces

One hero prop or structure per important area, used once, to make the area recognisable and give it a name. Spend real effort here and almost none on dumpsters.

### 5. Set dressing and story

Layer from large to small, and in the order history happened (see below). Place detail in clusters with empty space between them, and put the most detail where players slow down and look. See `references/set-dressing-and-storytelling.md`.

### 6. Readability and performance check

Walk the level as a player. Can enemies and interactive objects be seen against the background at gameplay distance? Does every route still read as a route? Then profile, and cut detail the player never sees.

## Readability rules

Decoration adds information and noise at the same rate. The job is to keep the first and control the second.

- **Everything is a signal.** If ivy covers buildings that cannot be entered and open buildings are clear of it, ivy has become a navigation aid. Whatever convention is chosen, apply it everywhere, or it turns into a lie.
- **Cluster.** Group related props, then leave a rest area. Place one, duplicate it smaller, rotate, offset, repeat, so clusters look grown, not sprinkled. Grouped objects also cast one large shadow where scattered ones cast many small noisy ones.
- **Value before colour.** Keep the ground a different value from the walls, and keep large surfaces plain. In competitive or fast games, keep materials close in value and avoid deep shadow where players need to see each other.
- **Reserve colours.** If red means explosive or yellow means climbable, nothing else may be that colour. Avoid fully saturated base textures, which leave lighting no room to work.
- **Materials must read at distance.** Wood should look like wood from fifty metres, and metal should not be mistaken for plastic. This matters most when material affects play (footstep noise, bullet penetration).
- **Do not rely on shape or colour psychology.** Claims that particular shapes or colours make everyone feel a particular way are unreliable. Rely on contrast, convention inside the game, and what players have been taught.

## Storytelling in layers

To make a place believable, build its history in the order it happened (after Naughty Dog's Andres Rodriguez):

1. **As built.** What was this place for, in what architectural style, when it was new and clean?
2. **As used.** Who works and lives here, and what do they leave lying around? Wear appears where hands and feet go.
3. **What happened.** The event that made this moment in the game: a party, a robbery, a battle, an evacuation. Ask what that event would physically do to this room.
4. **Time since.** Dust, damp, rust, plants. Growth follows cracks and water.
5. **Vignettes.** A few small arrangements that reward a close look. Late, optional, and worth it.

Environmental storytelling shows what already happened. It cannot show what is happening now; that needs characters, animation or scripting. Each story should be readable in a glance and should support the level's purpose. A dramatic scene in a place the player must hurry through will go unseen.

## Small teams, bought kits and generated meshes

- **Leverage beats volume.** A kit of twenty to thirty pieces can build dozens of rooms. Lighting, fog and colour grading are the cheapest quality multipliers available; spend there first.
- **One kit, one look.** Mixing marketplace packs produces mismatched scale, texel density and material response. Pick a base kit and bring everything else to it: rescale, re-material, regrade.
- **AI-generated meshes** arrive at arbitrary scale with uneven texture detail, baked-in lighting, heavy geometry and no collision. They suit unique props and hero pieces better than modular walls, which need exact dimensions. Normalise each one on import: scale against the scale figure, set the pivot, add simple collision, check it under the level's lighting beside kit pieces, and reduce it or let the engine's virtualised geometry handle it.
- **Keep animation needs low** when the pipeline is weak at it: favour static dressing, lights, particles and audio for life, over anything that must move convincingly.
- **Build a prop zoo.** One map with every prop and material on a grid under the level's lighting. Inconsistent ones stand out immediately.

## Output

For a design request, deliver:

1. The environment brief, including the five planning answers and the layered history.
2. A lighting plan: key source, mood, and the lights for wayfinding and gameplay.
3. The kit and asset list with priorities, and what to cut first.
4. A set-dressing plan by area: hero piece, clusters, vignettes, conventions.
5. The key views to check, and what each must communicate.

When reviewing a scene, name what the eye lands on first and whether that is the right thing; then lighting, then value and noise, then story, in that order.

## Reference files

- `references/lighting.md` - light types, the four passes, motivated light, three-point and area strategies, common faults
- `references/modular-kits.md` - planning, footprints, naming, stress tests, hiding repetition
- `references/set-dressing-and-storytelling.md` - layers of detail, clustering, vignettes, reading a space
- `references/unreal-notes.md` - UE5 features that matter for environment work and what to verify
- `references/sources.md` - where this material comes from
