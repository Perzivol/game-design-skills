# Enemy AI and Boss Design Reference

Guidance for building enemy AI with Behavior Trees and designing multi-phase boss encounters in UE5.

## Table of Contents
1. [Enemy AI Architecture](#enemy-ai-architecture)
2. [Behavior Tree Patterns](#behavior-tree-patterns)
3. [Enemy Archetypes](#enemy-archetypes)
4. [Group Encounter Design](#group-encounter-design)
5. [Elite Variant System](#elite-variant-system)
6. [Boss AI Framework](#boss-ai-framework)
7. [Boss Phase Design](#boss-phase-design)
8. [Arena Design Principles](#arena-design-principles)

---

## Enemy AI Architecture

### Class Hierarchy

```
AActor
└── ACharacter
    └── AEnemyBase (C++)
        ├── Components: StatsComponent, CombatComponent, StaggerComponent
        ├── DataTable row reference for stats
        ├── Patrol path reference (spline or point array)
        ├── Detection settings (sight radius, hearing radius)
        └── Loot table reference
```

Each enemy type is a Blueprint child of AEnemyBase, overriding visual assets and DataTable row but sharing all C++ logic.

### AIController Setup

```
AAIController
└── AEnemyAIController (C++)
    ├── Owns and runs the Behavior Tree
    ├── Owns the Blackboard
    ├── Uses AIPerception component (sight + hearing senses)
    └── Binds perception events to Blackboard updates
```

**Key Blackboard keys:**
- `TargetActor` (Object) — the player, set when detected
- `PatrolLocation` (Vector) — next patrol destination
- `DistanceToTarget` (Float) — updated each tick when target exists
- `bCanSeeTarget` (Bool) — line of sight status
- `bIsStaggered` (Bool) — set by StaggerComponent delegate
- `CombatState` (Enum) — mirrors the enemy's ECombatState

### Perception Setup

Use `UAIPerceptionComponent` with `UAISenseConfig_Sight` and optionally `UAISenseConfig_Hearing`.

- Sight radius: 15-20m for basic enemies, 25-30m for ranged, 10m for ambush types
- Sight angle: 60-90 degrees (frontal cone)
- Hearing radius: 10-15m (triggers on player attacks, sprinting)
- Lose sight time: 3-5 seconds before returning to patrol

On perception update, set or clear `TargetActor` in the Blackboard. The Behavior Tree reacts to this key's presence/absence.

---

## Behavior Tree Patterns

### Basic Melee Enemy Loop

```
Root (Selector)
├── [1] Combat Sequence (Decorator: TargetActor IS SET)
│   ├── MoveTo TargetActor (Acceptable Radius: attack range)
│   ├── Service: UpdateDistanceToTarget
│   ├── Selector
│   │   ├── Attack Sequence (Decorator: Distance < AttackRange)
│   │   │   ├── Wait (telegraph delay: 0.5-1.0s)
│   │   │   ├── Task: ExecuteAttack
│   │   │   └── Wait (recovery: 0.5-1.5s)
│   │   └── Chase (Decorator: Distance >= AttackRange)
│   │       └── MoveTo TargetActor
│   └── Cooldown after attack (1-3 seconds, varies by enemy type)
│
├── [2] Patrol Sequence (Decorator: TargetActor IS NOT SET)
│   ├── Task: FindPatrolPoint
│   ├── MoveTo PatrolLocation
│   └── Wait (idle at point: 2-5s)
│
└── [3] Return to Spawn (Decorator: distance from spawn > leash range)
    └── MoveTo SpawnLocation
```

**Leash range:** Every enemy has a maximum distance from their spawn point. Beyond this, they break combat and return. This prevents kiting exploits and keeps encounters contained.

### Telegraph System

Telegraphs are critical for fair Soulslike combat. Every enemy attack must have a visible warning:

- **Animation telegraph:** A distinct wind-up animation (raised arm, pulled-back weapon, glowing VFX charge-up) that lasts 0.5-1.5 seconds depending on attack power
- **Audio telegraph:** A grunt, growl, or whoosh sound that starts during wind-up
- **Timing consistency:** The same attack always has the same telegraph duration. Players learn to read and react.

In the Behavior Tree, the telegraph is the `Wait` node before `ExecuteAttack`. The wait duration comes from the enemy's DataTable.

### Cooldown Between Attacks

After attacking, enemies should pause before their next action. This creates the dodge→punish rhythm that defines Soulslike combat. Without cooldowns, enemies feel relentless and unfair.

- Basic melee: 1.5-3.0 second cooldown
- Fast enemies: 0.5-1.0 second cooldown, but attacks are weaker
- Ranged enemies: 2.0-4.0 second cooldown between projectiles
- Bosses: variable cooldowns that decrease in later phases

---

## Enemy Archetypes

Design enemies around a single behavior identity. Each archetype teaches the player one lesson.

### Melee Rusher
- **Identity:** Charges straight at the player, punishes hesitation
- **Pattern:** Detect → sprint to melee range → telegraph (0.5s) → single heavy swing → long recovery (2s)
- **Counter:** Dodge the swing, punish during recovery
- **Group role:** Forces the player to move, breaks camping

### Swarm
- **Identity:** Individually weak, dangerous in numbers (4-8 per spawn)
- **Pattern:** Move toward player in loose group → staggered light attacks from different angles
- **Counter:** Wide-arc weapons (greatsword, axe cleave), kiting, AoE
- **Group role:** Overwhelms stamina if ignored, easy to dispatch individually

### Ranged Caster
- **Identity:** Stationary threat that controls space with projectiles
- **Pattern:** Stay at range → lob projectile with 1-second travel time → relocate if player gets close
- **Counter:** Close distance and attack, use environment for cover
- **Group role:** Priority target that punishes tunnel vision on melee enemies

### Tank/Sentinel
- **Identity:** High health, blocks frontal attacks, demands positioning
- **Pattern:** Advance slowly → shield bash if player is in front → overhead strike with long wind-up
- **Counter:** Flank for back attacks, stagger to break guard, dodge the overhead
- **Group role:** Absorbs attention while other enemies attack from sides

### Ambusher
- **Identity:** Appears suddenly, hits hard, retreats
- **Pattern:** Hidden/burrowed until player is in range → burst emerge → 1-2 fast hits → retreat/reposition
- **Counter:** Learn spawn locations, listen for audio cues, punish during retreat
- **Group role:** Disrupts combat rhythm, forces 360-degree awareness

---

## Group Encounter Design

Soulslike encounter difficulty comes from enemy COMPOSITION, not individual enemy strength.

### Composition Principles

- **Never more than 1-2 archetypes per encounter.** Player needs to read and respond to a manageable number of patterns.
- **Always include a clear priority target.** A ranged caster, a healer, or a buffer that the player should eliminate first.
- **Stagger spawn timing.** Don't spawn all enemies simultaneously. Stagger by 1-3 seconds so the player isn't immediately surrounded.
- **Scale encounter size to the space.** Tight corridors: 2-3 enemies max. Open spaces: 4-8 enemies. Arenas: 6-12.

### Encounter Difficulty Curve

```
Easy path encounters:    3-4 basic melee + 1 ranged
Medium path encounters:  4-5 mixed types + 1 elite
Hard path encounters:    6-8 mixed types + 2 elites or 1 mini-boss
```

### Enemy Communication System

When multiple enemies are in combat, they should coordinate (loosely) to avoid all attacking simultaneously:

- Use a shared "attack token" system: only 1-2 enemies can be in their attack animation at once
- Other enemies circle, reposition, or play idle-combat animations
- When a token holder finishes attacking, it releases the token for another enemy
- This creates the rhythmic attack/dodge pattern that feels fair even against groups

Implement with a simple token pool on a manager actor or directly on the group's spawning encounter actor.

---

## Elite Variant System

Any enemy can spawn as an elite with these modifications (applied via DataTable multipliers, not new classes):

- Health: ×2.0
- Damage: ×1.3
- Stagger resistance (poise): ×1.5
- One additional attack pattern (defined per archetype in DataTable)
- Guaranteed medium health drop on death
- Chance for rare loot roll
- Visual: emissive glow material overlay + scale ×1.15

Elites use the same Behavior Tree as their base type but with an additional Decorator that enables the bonus attack when the Blackboard flag `bIsElite` is true.

---

## Boss AI Framework

Bosses use a specialized AI controller that extends the enemy AI controller with phase management.

### Architecture

```
AEnemyAIController
└── ABossAIController (C++)
    ├── CurrentPhase (int32, 1-3)
    ├── PhaseThresholds (TArray<float>: [0.6, 0.3]) — health % triggers
    ├── PhaseTransitionMontage per phase
    ├── Separate Behavior Tree per phase (or subtree switching)
    └── OnPhaseChanged delegate
```

**Phase transition flow:**
1. StatsComponent broadcasts OnHealthChanged
2. BossAIController checks if health crossed a threshold
3. If threshold crossed: interrupt current Behavior Tree, play transition montage
4. During montage: boss is invulnerable, spawn health orbs, change arena VFX
5. After montage: switch to next phase's Behavior Tree, update boss health bar UI

### Per-Phase Behavior Trees

Each boss phase should have its own Behavior Tree (or a shared tree with Decorator-gated subtrees per phase). Phase 1 has the simplest patterns. Phase 2 introduces new attacks or modifies existing ones (faster, wider, elemental). Phase 3 is the desperation phase with chained attacks and shorter windows.

---

## Boss Phase Design

### Phase 1 (100-60% HP): Teaching Phase
- 2-3 attack patterns with generous telegraphs (1.0-1.5 second wind-ups)
- Long recovery windows (2-3 seconds) for the player to learn and punish
- Predictable pattern sequencing (the boss tends to follow a rotation)
- Purpose: teach the player the boss's rhythm without feeling unfair

### Phase 2 (60-30% HP): Escalation Phase
- Existing attacks become faster (reduce telegraph by 20-30%)
- 1-2 new attacks are introduced, often building on Phase 1 patterns
- Attacks may chain (2-hit combos instead of singles)
- Arena may change (destruction, new hazards, different lighting)
- Small health orbs drop at transition to reward reaching this phase

### Phase 3 (30-0% HP): Desperation Phase
- All attack cooldowns reduced significantly
- 3-4 hit chains that test dodge stamina management
- One signature "ultimate" attack with a dramatic tell and high damage
- Shortest punish windows — only 1-2 hits before the boss acts again
- The boss is closest to death so pressure is mutual — player is rewarded for playing tightly

### Phase Transition Cinematics
- Brief (3-5 second) untargetable animation where the boss transforms, powers up, or rages
- Camera may pull back for dramatic effect
- Scatter 2-3 small health orbs during transition as a breather reward
- Change boss music layer (add instruments, increase tempo)
- Change arena lighting or VFX (new fog color, particle effects, destruction)

---

## Arena Design Principles

Boss arenas should serve the combat, not just look cool.

### Size
- Arena should be roughly 3-4× the boss's attack range in radius
- Too small: player can't dodge, feels unfair
- Too large: player can kite indefinitely, trivializes the fight
- Circular or oval shapes work best for camera and movement flow

### Pillars and Cover
- Destructible pillars give the player temporary cover (especially against charge attacks)
- Pillars should break in Phase 2, removing cover as difficulty increases
- 3-5 pillars is typical — enough to use tactically, few enough that they don't block visibility

### Boundaries
- Invisible walls feel bad. Use arena geometry (cliffs, walls, water) as natural boundaries
- Boss should not be able to push the player outside the arena
- If the boss has a charge attack, ensure the arena boundary stops the charge cleanly

### Spawn Points
- Player enters from one side
- Boss spawn/reveal is opposite
- This gives the player a few seconds to observe the boss before combat begins
- Health orbs from phase transitions should scatter to accessible positions (not behind the boss)

### Lighting
- Boss arena should be the best-lit area in the level — the player needs to see attack telegraphs clearly
- Phase transitions can change lighting (warm to cold, bright to dim, add fog)
- Lumen handles this dynamically — use post-process volumes and emissive materials that change at phase transitions
