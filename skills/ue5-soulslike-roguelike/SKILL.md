---
name: ue5-soulslike-roguelike
description: Best practices for designing and building Soulslike and roguelike games in Unreal Engine 5 with C++. Use this skill whenever the user is working on melee combat systems, stamina-based action combat, dodge/roll mechanics, hit-stop/hit-react/stagger systems, lock-on targeting, enemy AI for action games, boss fight design, procedural level generation for roguelikes, run-based progression, permadeath loops, weapon systems, loot tables, camp/hub upgrade systems, PCG framework usage for game levels, seed-based deterministic generation, or any game design question involving Soulslike combat feel or roguelike structure in Unreal Engine. Also trigger when the user asks about animation-driven combat, root motion attacks, combo systems, i-frames, Data Tables for game balance, Behavior Trees for enemy AI, or level streaming for procedural games. Trigger even for general game design questions about Soulslike or roguelike genres if UE5 is the engine being used.
---

# Soulslike & Roguelike Game Development in UE5

This skill provides battle-tested patterns, architecture guidance, and design principles for building Soulslike combat games and roguelike run-based games in Unreal Engine 5 using C++.

## How to Use This Skill

This file covers architecture and design principles. For deep dives on specific subsystems, read the relevant reference file:

- `references/combat-systems.md` — Combat components, animation-driven attacks, hit detection, stagger, stamina, combo systems, hit-stop, camera shake, weapon data
- `references/enemy-ai-and-bosses.md` — Behavior Trees, enemy state machines, boss phase design, group composition, elite variants
- `references/procedural-and-roguelike.md` — PCG framework, level streaming, seed-based generation, run management, loot tables, meta-progression

Read the reference file relevant to the current task before writing code or giving design advice.

---

## Core Architecture Principles

### 1. Component-Based Combat Architecture

Build combat as composable ActorComponents on the character, not monolithic classes. Each system is a self-contained component that communicates through delegates and interfaces.

**Recommended component breakdown:**
- `UCombatComponent` — state machine (Idle, Attacking, Dodging, Staggered, Dead), manages transitions
- `UStatsComponent` — health, stamina, regen rates, stat modifiers, death broadcast
- `UComboComponent` — tracks combo index, manages input buffering, validates transitions
- `UDodgeComponent` — dodge roll execution, i-frame window, stamina cost, cooldown
- `UTargetingComponent` — lock-on acquisition, target switching, camera interpolation
- `UStaggerComponent` — poise/stagger meter, threshold tracking, stun trigger
- `UHitStopComponent` — time dilation on hit, camera shake triggers

This scales because each component can be tested independently, reused across character types, and toggled on/off for different enemy archetypes.

**Why not GAS (Gameplay Ability System)?** GAS is powerful but carries enormous complexity. For Soulslike combat where the feel of individual frames matters, a lighter animation-driven component architecture gives more direct control over timing. GAS is better suited for games with dozens of abilities and complex buff/debuff stacking. If your game has fewer than ~15 distinct player actions, custom components are almost always the better choice for a small team.

### 2. Animation-Driven Combat (Not Code-Driven)

Soulslike combat feel comes from animation commitment. The animation is the source of truth — code responds to it, not the other way around.

**The golden rule:** Never move the character or activate hit detection from code timers. Use root motion for movement and Anim Notifies for everything else.

- **Root motion** drives attack lunges, dodge rolls, and repositioning. This ensures the character's position matches exactly what the animation shows.
- **Anim Notifies** trigger hit detection windows (AN_EnableHitDetection / AN_DisableHitDetection), combo branch points (AN_ComboWindow), i-frame windows, VFX, SFX, and camera shakes.
- **Montage sections** (wind-up → active → recovery) map to the three phases of every Soulslike attack. The player is committed during wind-up, dealing damage during active, and vulnerable during recovery.

**Blueprint vs C++ division for animation:**
- C++ owns the combat state machine, damage calculation, and component logic
- Blueprints own Anim Montage playback, Anim Notify responses, Animation Blueprint state machines, and widget updates
- This split leverages each system's strength: C++ for deterministic logic, Blueprints for rapid animation iteration

### 3. Data-Driven Design with DataTables

Hardcoding weapon stats, enemy values, or loot probabilities into C++ is a trap that makes balancing painful. Use UE5 DataTables backed by USTRUCT row types.

```
FWeaponData (DataTable Row)
├── WeaponName (FName)
├── BaseDamage (float)
├── AttackSpeed (float)  
├── StaminaCost (float)
├── StaggerDamage (float)
├── Range (float)
├── ComboMontages (TArray<UAnimMontage*>)
├── HeavyMontage (UAnimMontage*)
├── WeaponMesh (UStaticMesh*)
└── DamageType (EDamageType enum)
```

Load weapon data from the DataTable at runtime. When balancing, edit the DataTable in-editor — no recompile needed. This applies equally to enemy stats, loot drop tables, boss phase thresholds, upgrade costs, and resource spawn rates.

### 4. Delegate-Driven Communication

Components talk to each other through multicast delegates, not direct references. This prevents tight coupling.

Example: StatsComponent broadcasts `OnHealthChanged` and `OnDeath`. The HUD widget, enemy AI, hit react system, and audio system all bind to these delegates independently. None of them need to know about each other.

```
// In StatsComponent.h
DECLARE_DYNAMIC_MULTICAST_DELEGATE_ThreeParams(FOnHealthChanged, float, NewHealth, float, MaxHealth, float, Delta);

UPROPERTY(BlueprintAssignable)
FOnHealthChanged OnHealthChanged;
```

### 5. Blueprint Execution Order Matters

When wiring combat systems in the editor, the order of operations is critical and the source of most "it works in code but breaks in editor" bugs.

**Weapon setup order:** SpawnActor → Equip() → AttachActorToComponent → CreateWidget. Calling Equip after Attach will reset the attachment. Calling CreateWidget before Equip means the widget has no weapon data.

**General principle:** Always call your C++ initialization function (Equip, Initialize, Setup) before performing any Blueprint-side attachment or UI creation that depends on that initialization.

---

## Soulslike Combat Design Principles

### Attack Commitment
Every attack has three non-cancellable phases: wind-up, active frames, and recovery. The player cannot dodge or block during wind-up or recovery (with rare exceptions for cancel-on-hit). This is what makes combat "weighty" — decisions have consequences.

### Stamina as Resource Gate
Stamina prevents spam. Every offensive and defensive action costs stamina. When stamina is depleted, the player can't attack or dodge, creating vulnerability windows. Stamina should regenerate only when the player is not performing actions, with a short delay after the last action before regen begins.

### I-Frames on Dodge
Dodge rolls grant invincibility frames during a specific window (typically the first 30-50% of the dodge animation). This is tracked by the DodgeComponent and communicated to the damage system. Damage checks must query dodge state before applying damage.

### Hit Reactions Tell the Player What Happened
Every hit should produce visible feedback on BOTH the attacker and the target:
- **Attacker:** hit-stop (2-4 frame pause via time dilation), camera shake, SFX, VFX (sparks/slash trails)
- **Target:** hit react animation (flinch/knockback montage), health bar flash, damage number (optional)

Without these, combat feels "floaty" regardless of how correct the underlying math is.

### Stagger Creates Openings
A hidden poise/stagger meter fills from received hits. When full, the enemy enters a staggered state (stunned for 1-3 seconds), creating a punish window. Different weapons contribute different stagger damage. This rewards aggressive play and weapon choice.

### Boss Design: Three-Phase Structure
Every boss should have three distinct phases tied to health thresholds. Each phase introduces new attacks or modifies existing ones. Phase transitions should be dramatic (arena change, new VFX, cinematic pause). Small health drops during transitions reward the player for reaching the next phase.

---

## Roguelike Architecture Principles

### Run Manager as Central Authority
A single RunManager actor (placed in the persistent level) owns the current run's state: seed, current path, collected loot, run modifiers, and progression. It persists across level transitions and is the source of truth for everything run-related.

### Seed-Based Deterministic Generation
All procedural decisions during a run must flow from a single seed value. Use `FRandomStream` initialized with the seed — never `FMath::Rand()`. This guarantees identical layouts for identical seeds, enabling seed sharing.

```cpp
FRandomStream RunStream;
RunStream.Initialize(RunSeed);
int32 PathIndex = RunStream.RandRange(0, AvailablePaths.Num() - 1);
```

### Hand-Crafted Rooms, Shuffled Connections
The best roguelike level design uses human-designed encounter spaces connected in procedural arrangements. Each room or outdoor space is a hand-built sub-level with designed enemy placements, cover, and sightlines. The procedural system chooses WHICH rooms connect and in WHAT order — not what's inside them.

### Level Streaming for Procedural Levels
Use UE5's level streaming (not World Partition) for roguelike level assembly. The persistent level contains the RunManager and player. Sub-levels are loaded/unloaded as the player moves through the run. Key gotcha: World Partition (default in newer templates) is incompatible with traditional level streaming. Start from an Empty Level as your persistent level.

### PCG for Environmental Variation
Use UE5's PCG Framework for visual scatter (plants, rocks, rubble, clutter) within hand-crafted room layouts. This prevents rooms from looking identical across runs even when the gameplay layout is the same. Use the seed to drive PCG so scatter is deterministic per-seed.

**Hybrid PCG architecture:** Use native PCG graph nodes for sampling, density filtering, and mesh spawning. Write custom C++ PCG nodes (inheriting `UPCGSettings`) only for game-specific logic like loot placement or enemy spawn rules.

### Meta-Progression: Unlocks, Not Power Creep
Permanent progression should expand options (new weapons, new structures, new paths), not make the player numerically stronger. If each run becomes easier because of meta-progression, the roguelike tension disappears. Gate progression behind skill-based milestones (boss defeats), not resource grinding.

### Threshold Corridors Hide Loading
Never show a loading screen between areas. Use narrow traversal corridors (10-15 seconds of walking) between combat spaces. Stream the next area asynchronously while the player walks. PCG layout data generates instantly at path selection; visual scatter loads per-segment as the player advances.

---

## Common UE5 Pitfalls for Action Roguelikes

| Problem | Cause | Fix |
|---|---|---|
| Actor's BeginPlay never fires | Placed in a sub-level that isn't loaded | Put always-present actors (RunManager, GameMode) in the persistent level |
| Weapon hits the player who swung it | OwnerCharacter null because Equip() wasn't called | Enforce SpawnActor → Equip → Attach order |
| PCG spawns invisible meshes | Using Skeletal Meshes (SK_ prefix) in Static Mesh Spawner | Use Nanite static mesh variants (SM_ prefix) |
| Dodge i-frames don't work | Damage system doesn't check dodge state | Query DodgeComponent before applying damage in DamageCalculator |
| Montage doesn't play | Animation Blueprint not using the correct skeleton or slot | Verify Montage targets the right skeleton; use a named slot in the AnimGraph |
| Level streaming fails silently | Persistent level uses World Partition | Use an Empty Level (no World Partition) as persistent level |
| Combat feels floaty | No hit-stop, no camera shake, no hit react animation | Add 2-4 frame time dilation, proportional camera shake, and hit react montage |
| Enemy AI freezes | Behavior Tree not assigned or Blackboard missing keys | Verify AIController class in enemy BP; check Blackboard asset has required keys |
| Balance changes require recompile | Stats hardcoded in C++ | Move all tunable values to DataTables |
| Root motion doesn't move character | Character Movement Component has root motion disabled | Enable "Root Motion from Montages" in the Character Movement Component |

---

## Build Order Recommendation

For a solo developer building a Soulslike roguelike, this sequence minimizes rework by building foundational systems first:

1. **Player movement + camera** — Third Person template gives you this free
2. **StatsComponent** — Health, stamina, death. Everything else depends on this.
3. **CombatComponent** — State machine for combat states
4. **WeaponBase + DataTable** — Data-driven weapons with hit detection via Anim Notifies
5. **DodgeComponent** — Dodge roll with i-frames
6. **TargetingComponent** — Lock-on system
7. **ComboComponent** — Input buffering and combo chains
8. **HitStop + CameraShake** — Juice that makes combat feel real
9. **StaggerComponent** — Poise system for enemies
10. **Basic enemy AI** — Patrol → detect → chase → attack using Behavior Trees
11. **Loot + drop system** — DataTable-driven drops
12. **RunManager** — Seed, run state, level streaming
13. **PCG environmental scatter** — Visual variety per run
14. **Boss AI framework** — Phase-based state machine extending enemy AI base
15. **Camp/hub + upgrades** — Persistent meta-progression
16. **Save system** — Serialize unlocks, camp state, settings

Each step builds on the previous. Don't skip ahead to bosses before basic enemy AI works. Don't build the camp before you have a working run loop.

---

## Key UE5 Features to Leverage

- **Lumen** — Dynamic GI eliminates lightmap baking, critical for procedural levels that change each run
- **Nanite** — High-poly environment art with automatic LOD, suited to dense, detailed scenes
- **PCG Framework** — Rule-based environmental scatter, deterministic with seed control
- **Niagara** — VFX for weapon trails, impact effects, fog, magic and elemental effects
- **Enhanced Input System** — Input buffering, contextual bindings (combat vs. menu vs. exploration)
- **Behavior Trees + Blackboard + EQS** — Enemy AI with environmental awareness
- **Anim Montages + Notifies** — Animation-driven combat timing
- **DataTables** — All tunable game data in editor-editable tables
- **Level Streaming** — Seamless area transitions for procedural runs

---

## Reference Files

Read the appropriate reference file before implementing a specific system:

| File | When to read |
|---|---|
| `references/combat-systems.md` | Building or modifying any combat component, weapon, or combat feel system |
| `references/enemy-ai-and-bosses.md` | Creating enemy AI, boss fights, or encounter design |
| `references/procedural-and-roguelike.md` | Working on run management, PCG, level streaming, loot, or meta-progression |
