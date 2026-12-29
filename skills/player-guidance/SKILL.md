---
name: "player-guidance"
description: "Use when players get lost or miss things in any game, or when making or reviewing a tutorial, first minute, hints, objective markers, HUD or puzzle clues, to teach by showing and cut extra text."
---

# Player guidance

Help players know what to do, where to go and how they are doing, with as little telling as the game allows. Works for any engine and genre.

**Use another skill for:** the shape and pacing of a level (level-design; its wayfinding notes go deeper on routes); lighting and dressing a scene (environment-design); how actions, hits and warnings feel (game-feel-tuning); which systems to have (game-design-core).

Times here are **starting values to tune by watching people play**.

## The balance to strike

Two things are true at once:

- Players enjoy working things out, and too much explaining bores them.
- Players miss things that look obvious to whoever built them.

So do not choose between subtle and obvious. Build a ladder: quiet clues first, stronger help only when someone is stuck.

AI-made games tend to fail on the telling side: pop-ups for every key, labels on things that are already clear, arrows everywhere, characters who say the answer. Check your own work for these.

## How to work

1. **Play or trace the part from a newcomer's view.** For each moment write: what they must know, how they find out now, what happens if they miss it.
2. **Read what already exists**: hint systems, markers, tooltips, settings, conventions. Change those before adding another layer.
3. **Sort every message** with the table below.
4. **Change one stretch first**, such as the first minute or one room. Show pictures or a clip from the real game camera.
5. **Test with someone new.** Hide the markers and say nothing. A bot can prove a route or a trigger works; it cannot show that a person understood.

| Message | Do |
|---|---|
| Repeats what a picture, sound or shape already shows | Remove |
| Teaches an action the space could teach | Move into the level |
| Needed only by people who are stuck | Show after a delay |
| Costs, numbers, rules with no visible form, lasting consequences | Keep, short, where the decision is made |
| Safety, accessibility, controls list, saving, purchases | Always keep |

Strategy, simulation and other rule-heavy games need more text than action games. Cut repetition there, not information.

## Teach without pop-ups

Use for the opening minutes and each new mechanic.

1. **One idea at a time.** List the actions a player needs first and drop the rest until later.
2. **Make the action the natural next thing.** A low wall in the only path teaches jumping. One enemy facing away teaches the attack.
3. **Make failure cheap.** The first gap has a floor below it. The first enemy hits softly. Trying again takes seconds.
4. **Safe, then tested, then combined** with something they already know.
5. **Catch those who miss it.** If the action has not been done after about 8 s in the spot that needs it, show the key or button. Remove it once done, and do not show it again.
6. Show prompts for the device in use and the player's own key settings.

People cannot guess a control with no hint in the world, such as holding two buttons. Tell them, briefly.

Offer a way to skip, and somewhere to look things up later.

**Check:** someone new gets through the opening unaided; someone experienced is not slowed down.

## Lead the eye

- **Lines on the way to the goal:** cables, rails, tracks, floor pattern, a row of lamps, a beam of light, moving water, a character walking there.
- **The strongest contrast in view belongs to what matters.** Things to use, reach or fear must differ clearly from the background in lightness. Quieten the background before brightening the object.
- Look at a small or blurred greyscale picture from the game camera. If the goal and the threats vanish, contrast is too low. Do not rely on hue alone.
- **One look, one meaning.** If a colour or lamp means "you can go here", use it everywhere it is true and nowhere else.
- **Fit the camera.** A distant tower helps in first person. A high camera with no horizon needs clues on the ground. A side view needs shape and light. In menus and boards, use size, spacing and position.
- Stay inside the art style. A dark game can lead with one warm light, without bright paint.

**Check:** the way can be found with arrows and markers hidden.

## Let players work it out

- Remove lines that state the solution. Keep the clues that make it possible.
- Give two or three separate clues for anything that blocks progress, so missing one is not fatal.
- Keep consistent rules, so a correct guess is rewarded.
- Leave optional secrets, combinations and jokes unexplained. Discovery is their reward.
- Confirm success clearly, and let a wrong try teach something.

**Check:** a tester can say afterwards why the answer was right.

## Help only when someone is stuck

Define **progress** for this game first: nearer to the goal, new area seen, objective item used, puzzle state changed. Being still is not always being stuck: the player may be reading, exploring, fighting or in a menu.

| Step | When, as a start | Example |
|---|---|---|
| 0 | Always | Layout, light and lines |
| 1 | About 20 s without progress | A soft pulse, flicker or sound at the goal |
| 2 | About 45 s | A clear highlight, or a line from a companion |
| 3 | About 90 s, or on request | A direct marker or a plain hint |

- Stretch these times for puzzles and exploration, where thinking is the game.
- Pause the clock in combat, menus, cutscenes and conversations.
- Step back down as soon as progress resumes.
- Never hold back what is needed for fairness: attack warnings, critical health, a teammate who needs help.
- Give a setting: always on, only when stuck, or off. Some players need constant markers.
- If most testers reach step 2 in the same place, fix the place, not the hint.

**Check:** no help on a direct run; help appears when the player stalls, and leaves when they move on.

## Put information in the world

For each item on the HUD ask: when is it needed, how exact must it be, and can the camera see a replacement?

- **Good candidates:** ammunition on the weapon, health on the body or armour, damage on a boss, fuel on a gauge, wind in the grass.
- **Keep on screen:** exact numbers used in decisions, timers, several units at once, anything read in a hurry.
- A tiny gauge on a gun works close up and fails from a high camera. There, use bigger signs such as posture, sound or visible damage, and keep the HUD.
- A HUD element may fade when it is full and nothing is happening. It must return before it matters.
- Do not label what is clear by itself. A health bar rarely needs the word "health".
- Give every sound cue a visual match and every colour cue a shape. Offer a plain HUD as an option.
- Replacing an approved HUD changes the look of the game, so ask first.

**Check:** from the real camera, on the smallest supported screen and in the busiest scene, a tester can say how they are doing.

## Report

Give a short table: what the player must know, how they learned it before, how they learn it now, and the fallback. Then list what was removed, what was kept and why, the delay values and where they live, how to turn the help on or off, and what still needs a real person to test.

## Source

Prompted by a community list of classic techniques on r/aigamedev, rewritten and extended. The method has not been proven on a finished game, so rely on playtests over this page.