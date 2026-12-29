---
name: "environment-patch-first"
description: "Use when building or fixing a game environment in the engine, for any camera or style, such as scenes that look flat, samey or empty, characters lost in the background, or a new area whose look needs proving."
---

# Prove an environment on one patch first

Build one screen-sized patch in the real engine, seen from the real game camera, and get it approved before making the rest. This is a working method, so it leans on other skills for the craft:

- **environment-design** for the brief, lighting passes, kits, set dressing and story.
- **level-design** for layout, pacing and greyboxing.
- **blender-scripting** and **hard-surface-modeling** for making the pieces.

If the project has its own environment skill or notes, read those first. They win over this one.

## How far to trust this

Most of it comes from one real project with a dark, realistic style and a high, tilted camera in Unreal Engine 5. One outdoor scene was built and lit this way, and the person making the game liked it and picked the light. The examples below come from that scene; swap in your own game's surfaces, props and story. Each rule is marked:

- **[Tested]** done there, and the result was seen in the engine.
- **[Judgment]** a rule we worked by, but never tested on its own.
- **[Untested]** reasoning for other cameras, engines or styles. Check it early.

## 1. Find out what is really wrong

1. Take a picture from the player's camera, at the distance the game starts at, during real play.
2. Put it beside the reference the person likes. Name what differs: ground, light, prop groups, walls, air.
3. Ask which difference bothers them most, or read it from their words. "It looks flat" can mean light, sameness or both. In that project light was blamed first, and the person corrected it: the ground looked the same everywhere. **[Tested]**
4. Write down how much the camera shows: visible width, depth, and how far ahead the player sees. The spacing rules below depend on it.

## 2. Set up safely

- Work in a copy or a branch. Put the new patch behind a switch, so old and new can be pictured in the same spot. **[Tested]**
- Save one fixed view: same place, camera, time of day, weather, random seed and characters. Every comparison uses it.
- Include the game's real characters. A scene without them hides the most common fault, which is people vanishing into it.
- Clear old props, holes and lights out of the patch area, and blend the surrounding terrain into it.

## 3. Build surfaces before props

The surface that fills most of the screen comes first.

| Camera | What fills the screen | Start with |
|---|---|---|
| Top-down or isometric | Ground | Ground variety **[Tested]** |
| Third person | Ground ahead, walls to about head height | Both together **[Untested]** |
| First person | Walls, ceiling and the far view | Walls at eye level and the view from each door **[Untested]** |
| Side-scrolling | Background layers and the walked edge | Clear separation between layers **[Untested]** |

Give each area three things:

1. **Its own surface.** A street, a floor, a garden and a cave should not share one material.
2. **A real edge.** A kerb, broken paving, spilled rubble or a bank, not a soft fade.
3. **A trace of what happened.** Ruts, scorch, footprints, a repair, papers.

**Spacing:** something about the surface should change within about a fifth of the visible width. That was 3 m on a 15 m wide screen. **[Judgment]** Leave calm areas where players fight or read the scene. A stylised game can make the change with shape and colour instead of fine detail. **[Untested]**

**Let one cause explain several details.** The bricks missing from the wall are the bricks in the rubble. The stones missing from the street lie around the hole. Water stands only where the ground dips. This makes a place look real without more kinds of props. **[Tested]**

Seat every object: heap the ground under rubble, and put dirt or debris at the base of walls and props.

## 4. Make pieces from one repeatable script

- Prefer a script with reusable parts (wall, beam, rubble, planks) over one-off models. The second wall should be a few lines. **[Judgment]**
- Keep separate meshes for things that behave differently: ground, walls, loose rubble, water, plants.
- Put broken outlines, openings and damage in the script's inputs.
- With one random stream, a piece added in the middle changes everything after it. Give each piece its own seed, or add new pieces at the end. **[Tested]**
- Preview in the modelling tool from the game's camera angle, then judge in the engine. The preview does not show the real light or materials.
- Bring one piece through the whole pipeline before making many. Check size, direction, materials, collision and how the light hits it.

## 5. Light it with numbered choices

Do this once the patch has its surfaces and real characters.

1. Make three or four lighting styles that differ clearly in direction, contrast and colour. Small variations of one idea are hard to choose between.
2. Picture all of them from the fixed view, plus one closer view of the characters.
3. Put them on one sheet, numbered, with the old light as 0. Say which you would pick and why.
4. Let the person choose by eye. When they have, build the other times of day from that choice and show those too.

**[Tested]** The person chose from numbered sheets, in one reply.

What to look for:

- Light in pools with real shade between them. A pool as large as the screen looks flat, so size it below the visible width.
- A visible source for each accent light.
- Warm against cold, if the style allows it.
- Mist adds depth in distant views, but it was the flattest of the four styles tried from above. **[Tested]**

**A number that catches flat light.** Save this as `light_ratio.py` and run it on pictures without text or UI. It needs Pillow and NumPy.

```python
import sys, numpy as np
from PIL import Image, ImageFilter
for file in sys.argv[1:]:
    im = Image.open(file).convert("RGB")
    im = im.resize((400, round(400 * im.height / im.width)), Image.LANCZOS)
    # The blur stops single stones and boards from counting as light.
    grey = np.asarray(im.convert("L").filter(ImageFilter.GaussianBlur(14)), float)
    low, high = np.percentile(grey, [5, 95])
    print(f"{file}: light is {high / max(low, .25):.1f} times the shade")
```

In the test scene, the light called "a little flat" measured 1.9 to 2.4 and the chosen one 3.1. Mist measured 2.2. The most contrast (5.4, moonlight) was not the pick, so use it to catch flat pictures and never to choose a winner. **[Tested, one scene]** Bright or stylised games will have other normal values, so measure pictures the person likes first. **[Untested]**

## 6. Separate characters from the background

Light alone did not fix this in the test scene. Grey clothes sank into grey stone under all four styles. **[Tested]** Work in this order:

1. Compare the clothes with the surface most often behind them: brightness first, then colour.
2. Change whichever is cheaper to change without harming the look: the clothes' tint or the ground's value.
3. Add a light that reaches only the characters, angled so this camera can see it. From above, a low rim light skims past heads and shoulders.
4. Make sure clothes, gear and anything carried receive that light as well as the body.
5. Shrink the picture to phone size. If you can't find everyone in a second, it isn't done.

Judge this by eye. A colour-distance number we tried barely moved when the characters visibly improved.

## 7. Design the path with the place

Agree the route before dressing a full area, because it decides where the detail and light go. The path rules below were checked on a map grid, not by players. **[Judgment]**

- One main path is the best lit and the most worn.
- Each clue is visible from the one before, so space them no further apart than the player can see ahead.
- Clues belong to the place: boot prints, a wire, a drain, spilled grain, lamplight through a door.
- Each level gets its own path shape and its own starting place. If every level opens on the same corner, they feel the same whatever comes later.
- Side routes rejoin further on. Long dead ends make people walk back.
- The goal hints at itself before it is seen, by sound, light or a change in the ground.
- If the camera can be blocked, decide early how walls and roofs open up.

## 8. Show it, fix it, then grow it

1. Send old above new, from the same view. List the faults you can see yourself.
2. Fix what the person names before starting anything new.
3. Separate "it looks right" from "it plays right". Before growing it, check walking, snagging, companions, whatever the game's actions touch (cover, projectiles, climbing) and frame rate on the slowest view.
4. After approval, build one full area. Get that judged, then move to the next.
5. Look at the patch's outer edge from the furthest zoom. A straight border gives it away. **[Tested: it did]**

## Choosing tools and saving usage

- Compare tools by making the same piece in each, placed in the same spot in the game. If they look equal, take the one with fewer steps.
- Count setup separately from the cost per piece, and say when a figure is an estimate.
- Most of the usage was re-reading a long conversation. Use few steps, and start a fresh conversation for each new job with a short handoff file.
- Check licence and price on the source's own page before using outside assets.

## Handoff file

End each stage with one page: where the copy is, the person's own words, how to rebuild and take pictures, reusable functions, settings chosen, what was checked, and **what was not checked**.