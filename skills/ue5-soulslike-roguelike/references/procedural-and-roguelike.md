# Procedural Generation and Roguelike Systems Reference

Implementation guidance for run management, PCG, level streaming, loot, and meta-progression in UE5.

## Table of Contents
1. [Run Manager Architecture](#run-manager-architecture)
2. [Seed-Based Determinism](#seed-based-determinism)
3. [Level Streaming for Procedural Runs](#level-streaming-for-procedural-runs)
4. [PCG Framework Usage](#pcg-framework-usage)
5. [Path Assembly System](#path-assembly-system)
6. [Loot and Drop Tables](#loot-and-drop-tables)
7. [Meta-Progression and Unlocks](#meta-progression-and-unlocks)
8. [Camp/Hub Systems](#camphub-systems)
9. [Save System Architecture](#save-system-architecture)
10. [Run Modifiers](#run-modifiers)

---

## Run Manager Architecture

The RunManager is a single actor placed in the persistent level that owns all run state.

```cpp
UCLASS()
class ARunManager : public AActor
{
    GENERATED_BODY()
public:
    // Run configuration
    UPROPERTY(BlueprintReadOnly) int32 RunSeed;
    UPROPERTY(BlueprintReadOnly) int32 CurrentZoneIndex;
    UPROPERTY(BlueprintReadOnly) FName CurrentPathName;
    UPROPERTY(BlueprintReadOnly) TArray<FName> CompletedSegments;

    // Run state
    UPROPERTY(BlueprintReadOnly) TArray<FCollectedResource> CarriedResources;
    UPROPERTY(BlueprintReadOnly) TArray<FName> FoundWeapons; // weapons found this run
    UPROPERTY(BlueprintReadOnly) TArray<FRunModifier> ActiveModifiers;

    // Deterministic random
    UPROPERTY() FRandomStream RunStream;

    // Delegates
    UPROPERTY(BlueprintAssignable) FOnSegmentCompleted OnSegmentCompleted;
    UPROPERTY(BlueprintAssignable) FOnRunEnded OnRunEnded;
    UPROPERTY(BlueprintAssignable) FOnPathSelected OnPathSelected;

    UFUNCTION(BlueprintCallable) void StartNewRun(int32 Seed = -1);
    UFUNCTION(BlueprintCallable) void SelectPath(FName PathName);
    UFUNCTION(BlueprintCallable) void CompleteSegment();
    UFUNCTION(BlueprintCallable) void EndRun(bool bSurvived);
};
```

**Placement:** The RunManager MUST be in the persistent level. If placed in a sub-level, BeginPlay will never fire if that sub-level isn't loaded. Verify by checking the Levels panel — the active level (bold) should contain the RunManager.

**Lifecycle:**
1. `StartNewRun()` — generates or accepts seed, initializes RunStream, resets state
2. `SelectPath()` — uses RunStream to determine segment layout for chosen path
3. `CompleteSegment()` — advances progression, triggers next segment load
4. `EndRun(bSurvived)` — if survived: transfer carried resources to persistent save. If died: discard.

---

## Seed-Based Determinism

Every random decision in a run must come from `FRandomStream`, never `FMath::Rand()` or `FMath::FRand()`.

```cpp
// CORRECT — deterministic, same result for same seed
FRandomStream Stream;
Stream.Initialize(12345);
int32 Value = Stream.RandRange(0, 10); // always same for seed 12345

// WRONG — non-deterministic, different each launch
int32 Value = FMath::RandRange(0, 10);
```

**Seed display:** Show the seed on the run summary screen after completion. Format it as a readable string (e.g., "EMBER-7734" by hashing the int seed into a word pair).

**Seed input:** Allow players to enter a seed before starting a run. Parse the string back to int32. If no seed is provided, generate one from system time.

**What the seed controls:**
- Which segments/rooms are selected for each path
- Enemy placement variations within segments
- Loot table roll results
- PCG scatter within segments (pass seed to PCG as initial seed)
- Rare event probability rolls

**What the seed does NOT control:**
- Player combat (obviously)
- AI decision timing within combat (slight variation is fine and expected)
- Frame-dependent physics interactions

---

## Level Streaming for Procedural Runs

### Why Not World Partition

World Partition (default in UE5 templates) automatically streams cells based on player position. This conflicts with roguelike design because you need explicit control over which areas are loaded and when. Traditional Level Streaming gives you this control.

**Setup:**
1. Create a new Empty Level as the persistent level (no World Partition)
2. Place always-present actors here: RunManager, GameMode, persistent audio, HUD
3. Create each segment/room as a separate sub-level
4. Load/unload sub-levels from RunManager using `UGameplayStatics::LoadStreamLevel` and `UnloadStreamLevel`

### Streaming Pattern

```
Player in Segment A → Segment B is loaded ahead (hidden)
Player enters corridor → Segment B becomes visible, Segment A starts unloading  
Player enters Segment B → Segment A fully unloaded
→ Segment C begins loading ahead
```

### Threshold Corridors

The narrow path between combat segments serves a dual purpose: it's a pacing breather AND a loading screen. Design corridors to take 10-15 seconds to traverse. This gives enough time for async level streaming to complete.

If the player somehow moves faster than loading completes, use a subtle visual barrier (fog wall, gate that opens, lift that arrives) that waits for the `OnLevelLoaded` callback before allowing passage.

---

## PCG Framework Usage

Use UE5's PCG Framework for environmental scatter WITHIN hand-crafted segments, not for generating the segments themselves.

### Architecture Decision

| Use native PCG graph nodes for | Use custom C++ PCG nodes for |
|---|---|
| Terrain surface sampling | Game-specific spawn rules (loot placement) |
| Density filtering and exclusion zones | Encounter difficulty scaling |
| Static mesh spawning (trees, rocks) | Seed-synchronized generation |
| Noise-based variation | Integration with RunManager data |

### PCG + Seed Integration

Pass the run seed to PCG graphs so environmental scatter is deterministic:

```cpp
// When loading a segment, configure its PCG component
UPCGComponent* PCGComp = SegmentActor->FindComponentByClass<UPCGComponent>();
if (PCGComp)
{
    PCGComp->Seed = RunManager->RunSeed + SegmentIndex; // unique per segment but deterministic
    PCGComp->Generate(); // regenerate with new seed
}
```

### Common PCG Pitfalls

- **Skeletal Meshes in Static Mesh Spawner:** Assets prefixed SK_ are skeletal meshes and incompatible with PCG's Static Mesh Spawner. Use SM_ prefixed Nanite static mesh variants.
- **Performance with dense scatter:** Use Hierarchical Instanced Static Mesh (HISM) output instead of individual actors for high-density scatter (grass, small rocks, debris).
- **Non-determinism:** If any PCG node uses a non-seeded random source, the scatter will differ between loads even with the same seed. Verify determinism by loading the same seed twice and comparing.

---

## Path Assembly System

The names below (zones, camp, forge) are placeholders; rename them to fit your game.

Paths are assembled from a pool of hand-crafted segments based on the run seed and player's chosen difficulty.

### Segment Pool Structure

```
Zone1_Segments/
├── Combat/
│   ├── Z1_Combat_Open_01 (Easy, 3-5 enemies)
│   ├── Z1_Combat_Open_02 (Medium, 4-6 enemies)
│   ├── Z1_Combat_Ruins_01 (Medium, tight spaces)
│   └── Z1_Combat_Den_01 (Hard, elite encounter)
├── Traversal/
│   ├── Z1_Corridor_Path_01
│   ├── Z1_Corridor_Bridge_01
│   └── Z1_Corridor_Ruins_01
├── Rest/
│   ├── Z1_Shrine_01 (healing shrine)
│   └── Z1_Camp_01 (lore + resources)
└── Boss/
    └── Z1_Boss_01
```

### Assembly Algorithm

```
1. Determine path length from difficulty (Easy: 4 segments, Medium: 5, Hard: 6)
2. Select segments using RunStream from the appropriate pools:
   - First segment is always a Combat (easy warm-up)
   - Middle segments alternate Combat and Traversal, with one Rest
   - Final segment before boss is always Traversal (threshold corridor)
   - Boss segment is fixed per zone
3. Generate the connection order
4. Assign PCG seeds to each segment (RunSeed + segment index)
```

### Path Differentiation

Different difficulty paths don't just have more/fewer enemies — they should feel different:

- **Easy path:** Open spaces, clear sightlines, forgiving geometry, crafting material drops
- **Medium path:** Mixed open/tight, environmental hazards (fog, elevation), weapon drops possible
- **Hard path:** Tight corridors, ambush opportunities, elite enemies, best loot, rare weapon drops

---

## Loot and Drop Tables

Use DataTables with weighted probability for all drops.

```cpp
USTRUCT(BlueprintType)
struct FLootTableRow : public FTableRowBase
{
    GENERATED_BODY()

    UPROPERTY(EditAnywhere) FName ItemID;
    UPROPERTY(EditAnywhere) EItemType ItemType; // Resource, Weapon, Consumable
    UPROPERTY(EditAnywhere) float DropWeight; // relative probability
    UPROPERTY(EditAnywhere) int32 MinQuantity;
    UPROPERTY(EditAnywhere) int32 MaxQuantity;
    UPROPERTY(EditAnywhere) int32 MinZoneRequired; // 0 = any zone
    UPROPERTY(EditAnywhere) bool bEliteOnly; // only drops from elites
};
```

**Rolling a drop:** Sum all valid weights, pick a random value from RunStream, iterate through the table accumulating weights until the threshold is crossed. This is the standard weighted random selection.

**Zone-gated drops:** Some items should only appear in deeper zones. The `MinZoneRequired` field filters the table before rolling, so Zone 1 enemies never drop Zone 3 materials.

**Guaranteed drops:** Elites and bosses should have a separate guaranteed drop table (always drops X) plus a bonus roll on the regular table.

---

## Meta-Progression and Unlocks

### Unlock Types
- **Weapons:** Found during runs, permanently unlocked at the Forge using resources after surviving
- **Structures:** Camp buildings purchased with resources, provide passive bonuses
- **Knowledge:** A scouting structure reveals path info, purchased with resources
- **Cosmetics (optional):** Visual camp upgrades, weapon skins, earned through achievements

### Progression Gates

Gate progression behind SKILL milestones, not resource grinding:
- Zone 2 access: defeat Zone 1 boss (one-time gate, permanent unlock)
- Zone 3 access: defeat Zone 2 boss
- Weapon unlocking: survive a run carrying the weapon + spend resources at Forge
- Camp structures: spend resources (resources are the grind, but access to content is not gated by resources)

### Power Creep Prevention

Meta-progression should expand OPTIONS, not make the player stronger:
- **Good:** New weapon type unlocked (different playstyle, not better damage)
- **Good:** Scouting structure reveals path rewards (information advantage, not power advantage)
- **Bad:** +10% damage upgrade that stacks across runs
- **Bad:** Starting health increases that trivialize early zones

Shelter upgrades (starting HP, stamina regen) should be minor and cap quickly. The primary benefit of camp upgrades should be convenience and information, not power.

---

## Camp/Hub Systems

The camp (or hub) is a small walkable space between runs. It starts minimal and grows as the player invests resources.

### Implementation

The camp is a separate persistent level (not a sub-level). It loads when the player returns from a run or starts the game. Camp state is serialized to the save file.

```cpp
USTRUCT(BlueprintType)
struct FCampState
{
    GENERATED_BODY()

    UPROPERTY(SaveGame) TMap<FName, int32> StructureLevels; // "Forge" → 2, "Shelter" → 1
    UPROPERTY(SaveGame) TMap<FName, int32> StoredResources; // "Wood" → 47
    UPROPERTY(SaveGame) TArray<FName> UnlockedWeapons; // permanently available weapons
    UPROPERTY(SaveGame) TArray<int32> DefeatedBosses; // zone indices of defeated bosses
};
```

### Visual Progression

Each structure has 3-4 visual tiers represented by different meshes or Blueprint actors. When the player upgrades, swap the visible actor. This gives tangible feedback that the camp is growing.

```
Forge Level 0: Flat stone + scattered tools (pre-build state)
Forge Level 1: Anvil + basic workbench + fire pit
Forge Level 2: Covered smithy + bellows + weapon rack
Forge Level 3: Full forge building + chimney smoke + ambient hammer sounds
```

---

## Save System Architecture

Roguelikes need two save categories:

### Persistent Save (survives across runs)
- Camp state (structure levels, stored resources)
- Unlocked weapons
- Defeated bosses (zone access)
- Player settings
- Statistics (total runs, deaths, fastest clear, etc.)

### Run Save (cleared on death or completion)
- Current run seed
- Current segment index
- Carried resources
- Found weapons (not yet unlocked)
- Active modifiers
- Run timer

**Implementation:** Use `USaveGame` subclass with `UPROPERTY(SaveGame)` tags. Serialize to slot using `UGameplayStatics::SaveGameToSlot`. Save persistent data whenever state changes (structure built, boss defeated, weapon unlocked). Save run data at segment transitions as a checkpoint.

**Death handling:** On player death, load the persistent save (unchanged) and delete the run save. The player loses all carried resources and found weapons. On successful return, transfer carried resources to persistent save, mark found weapons as available for unlocking.

---

## Run Modifiers

Run modifiers are optional difficulty/reward adjustments applied before starting a run. They modify existing system values — no new content required.

### Implementation

```cpp
USTRUCT(BlueprintType)
struct FRunModifier : public FTableRowBase
{
    GENERATED_BODY()

    UPROPERTY(EditAnywhere) FName ModifierName;
    UPROPERTY(EditAnywhere) FText DisplayName;
    UPROPERTY(EditAnywhere) FText Description;

    // Multipliers (1.0 = no change)
    UPROPERTY(EditAnywhere) float EnemyCountMultiplier;
    UPROPERTY(EditAnywhere) float EnemyHealthMultiplier;
    UPROPERTY(EditAnywhere) float ResourceDropMultiplier;
    UPROPERTY(EditAnywhere) float PlayerMaxHPMultiplier;
    UPROPERTY(EditAnywhere) float HealingShrineSpawnChance; // 0.0 = no shrines
    UPROPERTY(EditAnywhere) float RareDropMultiplier;
    UPROPERTY(EditAnywhere) float VisibilityRange; // fog distance override, 0 = default
    UPROPERTY(EditAnywhere) bool bAllElites; // all enemies spawn as elite
};
```

Modifiers stack multiplicatively. The RunManager applies them at run start by modifying the active DataTable values or by passing multipliers to spawning and loot systems.

### Unlock Condition

Modifiers unlock after the player defeats the Zone 1 boss for the first time. This ensures the base game is learned before adding complexity. Display modifiers in the camp's run-preparation UI.
