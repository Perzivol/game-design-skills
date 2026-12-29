---
name: "hard-surface-modeling"
description: "Use when modeling, cleaning up, checking or exporting hard-surface game assets in Blender for Unreal - vehicles, weapons, machinery, robots, buildings, props - including topology, bevels, UVs, baking, LODs and FBX."
---

# Hard-surface modeling for Unreal

Use this to plan, build, check and export static hard-surface meshes. For the Blender Python calls themselves, use the `blender-scripting` skill if it is available. Follow the project's own scale, axis, naming and material conventions where they exist; the values below are starting points for when nothing is set.

## Order of work

1. **Agree the size and role.** Real dimensions in metres, how close the camera gets, how many copies are on screen, and whether it is a hero, standard or background asset.
2. **Block out the silhouette** with simple shapes. Render it small and from the game's camera angle. Fix the shape here, not with detail later.
3. **Build non-destructively** with modifiers, keeping cutters editable.
4. **Add secondary shapes, then small detail.** Leave quiet areas so the detail reads.
5. **UV, bake and assign materials.**
6. **Run the export check** below, export, then look at the result inside Unreal.

Save a version of the .blend before applying modifiers, joining or decimating.

## Topology for static hard surfaces

- Quads matter for meshes that deform. On a static object, deliberately placed triangles are fine.
- N-gons on flat faces are fine while working. Triangulate before export so Blender, the bake and Unreal all use the same triangles.
- Spend polygons on the silhouette, large curves and areas near the camera. Remove edge loops on flat areas that change nothing.
- A clean 5k mesh beats a messy 3k one.
- Fix non-manifold edges, loose vertices, doubled faces and flipped normals before baking or export. Open shells and separate overlapping parts can be intentional; decide, do not ignore.

## Non-destructive modifier stack

1. Mirror, if symmetrical, with clipping on
2. Array, if repeating
3. Boolean, with cutters in their own hidden collection
4. Bevel, limited by weight or angle
5. Weighted Normal
6. Triangulate, last, for export

### Booleans

- Name cutters for what they do, such as `Truck_Cut_WheelArch`.
- Push cutters fully through or clearly past the surface. Faces that sit exactly on the same plane cause most failures.
- Start with the `EXACT` solver. Blender 5.0 renamed the old `FAST` solver to `FLOAT`, so older scripts that set `FAST` fail.
- After applying, merge by a tiny distance, delete loose geometry and check for non-manifold edges.
- If a boolean needs a lot of cleanup, change the cutter instead.

### Bevels and shading

- Nothing real has a perfectly sharp edge. Even a one-segment bevel catches light and makes an object look solid.
- Use one or two segments for game meshes. Scale the width to the object: a building and a pistol should not share a bevel width.
- Turn on Harden Normals or add a Weighted Normal modifier so large flat plates stay flat.
- Use two or three consistent bevel widths across related assets, so they look like they belong to the same world.

### Panel lines and small detail

- Model detail that breaks the silhouette. Put flat panel lines in the normal map, a trim sheet or decals.
- Floating detail: model the piece separately, sit it slightly above the surface, and bake it down or ship it as a decal-like mesh.
- Repeated parts (turrets, vents, antennas) should be one shared mesh placed many times, not unique geometry.

## Modular parts

- Choose one grid and keep it for the whole kit.
- Matching edges need the same vertex positions and count.
- Put each pivot where the part attaches or rotates: a door at its hinge, a wheel at its axle.

## UVs and texel density

- Texel density = texture pixels / surface size. Pick one target per asset class and hold it across the whole set. Common starting points: about 10 px/cm for things seen in close-up, 5 px/cm for large props, 2.5 px/cm for environment.
- A very large object, such as a building or a big vehicle, cannot reach those values with one unique texture. Use tiling materials, trim sheets, masks and decals, and keep unique bakes for hero areas.
- Put seams on hard edges and material borders. Split UV islands at hard edges when baking.
- Leave padding between islands: about 8 px at 1K, 16 px at 2K, 32 px at 4K.
- Straighten long rectangular islands. Overlap or mirror islands only where a unique bake or text is not needed.

## Baking high to low

- Apply transforms on both meshes and keep them in the same position. Name them `Part_high` and `Part_low`.
- Triangulate the low mesh before baking.
- Use a cage that fully surrounds the high mesh without touching neighbouring parts.
- Unreal uses DirectX-style normal maps (green channel pointing down). Blender bakes OpenGL-style by default, so set the bake's green channel to -Y or flip green on import. Do one or the other, never both.

| Problem | Usual cause | Fix |
|---|---|---|
| Wavy normals | Low mesh too coarse or smoothed across hard edges | Add support or split at hard edges |
| Black patches | Rays miss the high mesh | Grow the cage |
| Detail from another part | Cage reaches neighbouring geometry | Bake by matching names, or separate the parts |
| Gradients on flat plates | Averaged normals | Hard edges, bevels or weighted normals |
| Bumps look inverted | Wrong green channel | Flip green once |

## LODs and Nanite

Decide this per asset before hand-making anything:

- **Nanite on:** Nanite handles detail for opaque static meshes, so hand-made LODs are normally unnecessary. Still remove hidden and wasted geometry.
- **Nanite off** (for example, translucent parts such as windows): make LODs.

Starting targets for hand-made LODs: 100%, 50%, 25%, 12%. Remove internal edges and tiny bevels first, then secondary shapes, then reduce round parts. Keep the silhouette to the end. Keep the same pivot and material order on every LOD. Set switch distances by looking in the game, since viewing distance differs a lot between games.

## Export check

Run this in Blender on the export copy. It reports problems and changes nothing.

```python
import bpy, bmesh

def check_mesh(obj):
    """Return a list of problems on the evaluated mesh (modifiers included)."""
    problems = []
    if any(abs(s - 1.0) > 1e-4 for s in obj.scale):
        problems.append(f"scale not applied: {tuple(round(s, 4) for s in obj.scale)}")
    if obj.matrix_world.determinant() < 0:
        problems.append("negative scale (normals will flip)")
    if not obj.data.uv_layers:
        problems.append("no UV map")
    if not obj.material_slots or any(s.material is None for s in obj.material_slots):
        problems.append("missing or empty material slot")

    evaluated = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    mesh = evaluated.to_mesh()
    bm = bmesh.new()
    bm.from_mesh(mesh)
    counts = {
        "non-manifold edges": sum(not e.is_manifold for e in bm.edges),
        "loose vertices": sum(not v.link_edges for v in bm.verts),
        "faces with 5+ sides": sum(len(f.verts) > 4 for f in bm.faces),
        "zero-area faces": sum(f.calc_area() < 1e-10 for f in bm.faces),
    }
    triangles = len(bm.calc_loop_triangles())
    bm.free()
    evaluated.to_mesh_clear()
    problems += [f"{n} {name}" for name, n in counts.items() if n]
    size = tuple(round(d, 2) for d in obj.dimensions)
    print(f"{obj.name}: {triangles} triangles, size {size} m, {problems or 'OK'}")
    return problems

for obj in bpy.context.selected_objects:
    if obj.type == 'MESH':
        check_mesh(obj)
```

Report every finding. Open edges and n-gons are not always errors; say which are intentional.

## FBX to Unreal

```python
bpy.ops.export_scene.fbx(
    filepath="C:/path/to/SM_Asset.fbx",
    use_selection=True,
    object_types={'MESH'},
    use_mesh_modifiers=True,
    mesh_smooth_type='FACE',
    use_tspace=False,          # set True if the bake relied on Blender's tangents; needs triangles and quads only
    use_triangles=True,
    add_leaf_bones=False,
    bake_anim=False,
)
```

- Keep axis and scale settings the same as the project's existing exports. If there are none, export one simple test object with an obvious front and a known length, check its direction and size in Unreal, then lock those settings for every asset.
- The mesh's origin becomes its pivot in Unreal. Set it on purpose: where the object rotates, or where it sits on the ground.
- Unreal works in centimetres: 1 m in Blender should arrive as 100 units.
- Import normals from the file rather than recalculating them, or the bevel shading is lost.
- **Collision by name, in the same FBX:** `UCX_MeshName_01` for convex pieces, `UBX_` for boxes, `USP_` for spheres, `UCP_` for capsules. The part after the prefix must match the render mesh name exactly. Convex pieces must really be convex; build a complex shape from several.
- Prefer simple collision to using the render mesh.

## Naming

`SM_` static mesh, `SK_` skeletal mesh, `M_` material, `MI_` material instance, `T_` texture. Texture endings: `_D` or `_BC` base colour, `_N` normal, `_ORM` packed occlusion, roughness and metallic, `_E` emissive. No spaces, no `final` or `new`. Textures at power-of-two sizes.

## Before calling it done

- The silhouette reads at the distance the player will really see it.
- It looks right beside an existing asset: size, texel density, bevel width, materials.
- The export check is clean or each exception is explained.
- It has been seen in Unreal, facing the right way at the right size, with working collision. If you could not open Unreal, say so.

## Credit

Adapted from the "3d-modeling" skill by Vibeship (https://github.com/vibeforge1111/vibeship-spawner-skills), converted by omer-metin (https://github.com/omer-metin/skills-for-antigravity). Licensed under Apache License 2.0, https://www.apache.org/licenses/LICENSE-2.0. Modified: merged its reference files into one, cut to hard-surface work for Blender and Unreal, removed the character, sculpting, Unity and Godot parts, rewrote the export check, updated for Blender 5, and made the examples general.