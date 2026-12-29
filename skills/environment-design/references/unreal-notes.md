# Unreal Engine 5 notes for environment work

These are general UE5 practices that affect environment decisions. Engine features change from version to version; before giving exact settings, property names or menu paths, check the documentation for the version in use, and say so when a detail has not been checked.

## Lighting

- **Real-time global illumination and reflections (Lumen)** remove most light baking and make iteration fast: move a light and see the bounce. A directional light, a sky light and sky atmosphere can light a daytime exterior almost alone. Small bright emissive surfaces used as the only light for a room tend to give noisy results; back them with a real light.
- **Baked lighting** is still an option for fixed scenes on weak hardware, at the cost of iteration time and lightmap memory.
- **Exposure**: auto-exposure hides lighting decisions. Clamp it in a post-process volume while lighting.
- **Fog and atmosphere**: exponential height fog with volumetrics adds depth and light shafts cheaply. A little goes a long way; heavy fog flattens.
- **Post-process volumes** carry the colour grade. Grade last, after lights and materials are right, and never to fix them.
- **Shadow cost** is driven by how many shadow-casting lights overlap on screen. Turn shadows off on fills and small accents, and keep radii tight.
- **Light functions and IES profiles** give ordinary lights a believable throw pattern for little work.

## Geometry

- **Virtualised geometry (Nanite)** lets very dense static meshes render efficiently, which is what makes scanned and generated meshes practical. Support for foliage, masked and translucent materials, and deforming meshes has varied by version: check before relying on it for those.
- **Collision** is separate from render geometry. Dense meshes need simple collision made for them; using the full mesh for collision is slow and snags the player.
- **Level instances and packed level actors** turn a dressed room or a cluster into a reusable prefab. Useful for kit-built rooms, and for variants that are swapped at runtime.
- **Procedural placement (the PCG framework)** scatters foliage, debris and clutter by rule. Good for the tertiary layer and for large exteriors; hand-place anything near the main route.
- **Decals and vertex-painted material blends** are the cheapest way to break up modular repetition.

## Materials

- A small set of master materials with instances keeps a level's surfaces consistent and cheap to regrade.
- World-aligned (triplanar) projection is ideal for greybox and for large tiling surfaces, since scale stays fixed whatever the mesh size.
- Check materials in the level's actual lighting, on a prop-zoo map. Assets that look fine in a preview sphere often disagree with each other in the scene.

## Bringing in outside assets

For marketplace kits, scans and AI-generated meshes:

1. Scale against the project's scale figure, since units and proportions vary.
2. Set a sensible pivot (base centre for props, a grid corner for modular pieces).
3. Add simple collision.
4. Check texel density beside kit pieces, and remove baked lighting or shadow from albedo where it shows.
5. Assign or rebuild materials from the project's master materials so everything responds to light the same way.
6. Place it in the prop zoo under the level's lighting before using it.

Generated meshes are best as unique props. They rarely have the exact dimensions and clean edges modular walls need.

## Working with a level designer in one project

- Keep greybox and art in separate sublevels, layers or level instances, so that either can be hidden and neither blocks the other in source control.
- Agree which blockout shapes are locked for gameplay before replacing them.
- Binary assets cannot be merged. Use the source control system's exclusive checkout and keep maps split so two people are rarely in the same file.

## Performance habits

- Profile on the target hardware with the engine's GPU and stat views at intervals during the pass, and at the end too.
- The usual culprits are overlapping shadowed lights, overdraw from layered translucent effects and foliage, too many unique materials, and oversized textures.
- Upscalers recover frame rate and change how fine detail and thin geometry resolve. Judge final sharpening and detail density with the upscaler on.
