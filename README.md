# Game design skills for Claude

Eleven skills that help Claude design, review and build games. They work for any game; three are for particular genres.

## Skills

| Skill | Use it for |
|---|---|
| **Any game, any engine** | |
| [`game-design-core`](skills/game-design-core) | Core loop, choices, balance, progression, scope, playtests |
| [`game-feel-tuning`](skills/game-feel-tuning) | Impact, forgiving input, attack warnings, fair luck |
| [`player-guidance`](skills/player-guidance) | Tutorials, hints, HUD, stopping players getting lost |
| [`level-design`](skills/level-design) | Planning, layout, blockout and playtesting of levels |
| [`environment-design`](skills/environment-design) | Mood, lighting, modular kits, set dressing |
| [`environment-patch-first`](skills/environment-patch-first) | Proving a look on one small patch before building it all |
| **3D assets** | |
| [`blender-scripting`](skills/blender-scripting) | Building and exporting models with Blender Python |
| [`hard-surface-modeling`](skills/hard-surface-modeling) | Vehicles, weapons, machines and props, Blender to Unreal |
| **Particular genres** | |
| [`ue5-soulslike-roguelike`](skills/ue5-soulslike-roguelike) | Melee combat, bosses and run-based games in Unreal Engine 5 |
| [`social-stealth-sandbox`](skills/social-stealth-sandbox) | Hitman-style infiltration levels |
| [`coop-heist-level-design`](skills/coop-heist-level-design) | Payday-style co-op heists |

## Install

**Claude Code, all skills at once**

```
/plugin marketplace add Perzivol/game-design-skills
/plugin install game-design-skills@perzivol-game-skills
```

**Claude app, one skill at a time**

1. Download this repo and zip one folder from `skills/`, so that the folder itself is at the top of the zip.
2. In Claude, turn on code execution and file creation in Settings.
3. Open your skills list, choose to upload a skill, and pick the zip. See [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) for the current steps.

## Try asking

- "Here's my game idea. Use game-design-core to find the weakest part."
- "Design a 10 minute first level for my platformer."
- "Hits in my game feel weak. What should I change first?"

Numbers in these skills are starting points to tune by playing, not rules.

## Layout tool

Three of the level skills include `scripts/layout_tool.py`, which checks a level plan, draws it, and writes a greybox script for Unreal. It needs only Python 3.

```
python skills/level-design/scripts/layout_tool.py lint skills/level-design/assets/example-heist.json
```

## Credits

See [NOTICE.md](NOTICE.md) for sources and licenses.
