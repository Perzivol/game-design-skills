---
name: "game-feel-tuning"
description: "Use when actions or fights in any game feel weak, stiff, unfair or unlucky, or when adding hit freeze, screen shake, attack warnings, early or late button forgiveness, or crit and loot odds."
---

# Game feel tuning

Turns "it feels off" into one named change that can be built, switched off and compared. Works for any engine, 2D or 3D.

**Use another skill for:** what the systems and choices should be (game-design-core); lost players, tutorials, hints and HUD (player-guidance); building Unreal melee combat from the ground up (ue5-soulslike-roguelike, with this one for tuning).

Every number here is a **starting value to tune by playing**, not a rule. Tests can show that a change works as specified. Only a person playing can say it feels good, so never report that it does on your own judgment.

## Pick the job from the complaint

| What the person says | Look at | Fits | Skip when |
|---|---|---|---|
| Hits feel weak or floaty | 1. Weight | Melee, action, platformers, arcade; card and turn-based games in small doses | Text games, calm games |
| It ignores my buttons | 2. Forgiving input | Anything real-time | Input is already queued, as in turn-based games |
| I got hit out of nowhere | 3. Attack warnings | Anything with threats to react to | Surprise is the point and the cost is small |
| The luck is rigged | 4. Fair luck | Crits, drops, card offers, hit chance | Real gambling odds, or games where players count exact odds |

If several apply, do 2 and 3 before 1. Weight on top of unfair or unresponsive fights only decorates the problem.

## How to work

1. **Read what the game already does.** Search the code and data for the feature under other names (time scale, dilation, shake, impulse, buffer, queue, grace, wind-up, cast time, seed). Often it exists but is wired to the wrong event. In one real project a freeze already existed, but it stopped the whole battle and fired on rifle shots, while most sword hits had none. Moving it was the fix, not adding a second one.
2. **Say what you found** before replacing anything, including where the plan was wrong.
3. **Record the "before".** Capture one repeatable scene from the real game camera, with sound: same enemies, same place, same inputs. If an automatic player never does the action being changed, script a scene that does.
4. **Change one thing at a time.** Put each number in the game's data or config with its own off switch. Off must give the old behaviour exactly.
5. **Test the rule** (each section lists checks), then the existing tests.
6. **Record the "after"** in the same scene and put both side by side. If "before" is the new build with old numbers, say so.
7. **Ask for a verdict** on one or two plain questions, then stop until it comes.

## 1. Weight: freeze and camera kick

**Freeze on impact**
- Heavy hit: 40 ms. Kill or break on a large enemy: 70 ms. Useful range: about 30 to 80 ms.
- Hold only the attacker and the victim. Other enemies, the controls, the music and the interface carry on.
- Give it to heavy, deliberate hits. On rapid fire or damage over time it reads as stutter.
- When one swing hits several enemies, freeze once, not once per enemy. Add a short minimum gap between freezes.
- End the freeze on a real-time clock. A timer that runs on the slowed clock can last far too long.
- Restore the speed the character had before, which may not be 1. Clear the freeze on death, removal, pause and scene change.
- Presses made during the freeze must be kept.
- Online: do it locally as a visual effect. Never pause the shared simulation.

**Camera kick**
- Small, scaled to damage, gone within about 0.2 s, and fading rather than stopping dead.
- Cap the total. Many small hits must not add up to an earthquake.
- Distant events kick less.
- Move the camera only. Aim, hit checks and the interface must not shift.
- Add a 0 to 100% setting. Keep flashes away from rapid repetition, since they can trigger seizures.

**Also needed:** a victim reaction, and a sound that starts on the same frame as the hit. If those are missing, add them first.

**Check:** light attacks cause no freeze; a crowded fight does not stutter; speed always returns to normal; the kick never passes its cap; the setting at 0 removes it.

## 2. Forgiving input

| Trick | Meaning | Start at | Fits |
|---|---|---|---|
| Early press | Remember a press made just before it is allowed, then do it at once | 120 ms | Jump, dodge, attack, reload, use |
| Late press after an edge | Still allow the jump just after leaving a ledge | 100 ms | Games built on jumping |
| Late or near interaction | Accept a use, pick-up or revive just after stepping away | 100 ms | Anything with prompts |

The ledge trick only matters where jumping is a core skill. In other games carry the idea to the actions that matter.

- Store the time of the press, and use it only if it is still fresh. Clear it once used.
- Keep the newest action. Do not build a queue unless the game wants combos.
- Check every condition again when it fires: alive, not stunned, enough stamina, target still there.
- Clear it on death, stun, menu, weapon change and loss of control.
- One ledge gives one jump. Late jumps must not allow a free double jump.
- Measure in time, not frames, so it behaves the same at any frame rate.
- Letting a dodge cut off the end of an attack is a design choice about commitment. Follow what the game does now and ask before changing it.

**Check:** a press inside the window fires once; a press outside it never fires; nothing fires after death or a closed menu; results match at 30 and 120 frames per second.

## 3. Attack warnings

A player who gets hit should be able to say what they missed.

- List every threat with its warning time, pose, sound, ground mark, real hit area and the answer to it (step away, dodge, block, interrupt).
- Start at 0.4 to 0.6 s for ordinary attacks. Give more to heavier hits, to attacks with a long way to escape, and in crowds. Fast weak pokes can be shorter.
- Use at least two signals, normally a clear pull-back pose and a sound. Sound makes attacks from off screen fair. Do not rely on colour alone.
- Match the signal to the game's look. A dark, serious game may want a dull glint and a pose, not a bright flash.
- Give each attack type its own recognisable sound, and keep the same attack's timing consistent.
- The warning must begin when the wind-up begins. Sound files often open with silence or a slow fade, so **measure when the sound becomes audible**, not when it is triggered. In one project four warning sounds had to be replaced for this.
- The mark, the visible effect and the real hit area must match. Overlay the hit area to compare them.
- Escape must be possible: distance to safety divided by movement speed, plus about 0.25 s to react, has to fit inside the warning. If it does not, a dodge or block must work, or the area must shrink.
- When many enemies attack together, stagger them or limit how many may attack at once.

**Check:** each threat recorded once; warning time in play equals the data; sound audible near the start; hit area inside the mark; the intended answer works.

## 4. Fair luck

Independent rolls produce long streaks that feel broken. At a 70% chance, five misses in a row happen about once in 400 sets of five.

| Method | What it does | Use for |
|---|---|---|
| Rising chance | Starts below the stated chance, grows with each miss, resets on success | Crits, procs, common drops |
| Guarantee | Certain success after a set number of misses | Rare drops and rare rewards |
| Shuffled bag | Deal every result once, then reshuffle | Card offers, enemy variety, music |
| No immediate repeat | Leave out what was just shown or refused | Reward choices |

**Keep the average honest.** Adding a bonus or a guarantee on top of the old chance raises the real rate. A 5% drop with a guarantee on the 20th try is really about 7.8%. Either lower the base chance or state the true rate.

For a rising chance, the nth try since the last success has chance `step * n`:

| Wanted average | Step |
|---|---|
| 5% | 0.0038 |
| 10% | 0.01475 |
| 20% | 0.0557 |
| 25% | 0.0847 |
| 50% | 0.3021 |

For other values, solve for it:

```python
def average_rate(step):
    alive, tries, n = 1.0, 0.0, 1
    while alive > 1e-12:
        p = min(1.0, step * n)
        tries += n * alive * p
        alive *= 1 - p
        n += 1
    return 1 / tries

def step_for(target):          # 0 < target < 1
    lo, hi = 0.0, target
    for _ in range(50):
        mid = (lo + hi) / 2
        if average_rate(mid) < target:
            lo = mid
        else:
            hi = mid
    return hi
```

- Decide who owns the counter: per player and per kind of roll. Shared counters let players build up luck on weak targets and spend it on strong ones.
- Save the counter if progress is saved, or reloading resets it.
- Use the game's seeded random source, so the same seed and actions still give the same run.
- Decide on purpose whether enemies get the same treatment.
- If the game shows a chance, it should be true on average. Do not quietly bend odds people pay real money for; publish them, and check the current store and local rules.

**Check:** simulate at least 10,000 rolls. The average matches the target, the longest dry streak stays under the limit, and the same seed gives the same results.

## Report

For each change: what was there before, what changed, the numbers and where they live, how to switch it off, what was tested, the comparison clip, and what only the person can judge.

## Source

Prompted by a community list of classic techniques on r/aigamedev, rewritten and extended with lessons from one real project. The player there had not yet judged the result, so treat those lessons as ways to avoid mistakes, not proof of what feels good.