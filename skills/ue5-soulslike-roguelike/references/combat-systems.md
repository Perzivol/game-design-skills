# Combat Systems Reference

Deep implementation guidance for Soulslike combat in UE5 C++.

## Table of Contents
1. [Combat State Machine](#combat-state-machine)
2. [Animation-Driven Hit Detection](#animation-driven-hit-detection)
3. [Combo System and Input Buffering](#combo-system-and-input-buffering)
4. [Stamina System](#stamina-system)
5. [Dodge and I-Frames](#dodge-and-i-frames)
6. [Hit-Stop and Camera Shake](#hit-stop-and-camera-shake)
7. [Stagger and Poise](#stagger-and-poise)
8. [Lock-On Targeting](#lock-on-targeting)
9. [Weapon Data Architecture](#weapon-data-architecture)
10. [Damage Pipeline](#damage-pipeline)
11. [Healing Systems](#healing-systems)

---

## Combat State Machine

The CombatComponent manages a finite state machine with these states:

```
Idle → Attacking (on attack input, if stamina > cost)
Idle → Dodging (on dodge input, if stamina > cost, if not on cooldown)
Idle → Blocking (on block hold, if weapon supports block)
Attacking → Idle (on recovery end, via Anim Notify)
Attacking → Attacking (combo chain, via combo window Notify)
Attacking → Staggered (if hit during attack)
Dodging → Idle (on dodge end, via Anim Notify)
Any → Staggered (on stagger threshold reached)
Any → Dead (on health <= 0)
Staggered → Idle (on stagger recovery timer)
```

**Implementation pattern:** Use an enum `ECombatState` and a `SetCombatState()` function that validates transitions. Broadcast `OnCombatStateChanged` delegate so other systems can react.

```cpp
UENUM(BlueprintType)
enum class ECombatState : uint8
{
    Idle,
    Attacking,
    Dodging,
    Blocking,
    Staggered,
    Dead
};
```

Guard transitions to prevent invalid states: you can't attack while staggered, can't dodge while attacking (unless in a cancel window), can't do anything while dead.

---

## Animation-Driven Hit Detection

Hit detection uses a weapon trace that sweeps between frames during the active window.

**Setup:**
1. WeaponBase actor has two scene components marking trace start (blade base) and trace end (blade tip)
2. Anim Notify `AN_EnableHitDetection` starts the trace on Tick
3. Each Tick, trace from previous-frame positions to current-frame positions (4-point box trace for wide weapons, line trace for thrusts)
4. Anim Notify `AN_DisableHitDetection` stops tracing and clears the hit list
5. Track already-hit actors in a TSet to prevent multi-hits per swing

**Per-frame trace pattern:**
```
Frame N:   TraceStart_Prev ──────── TraceEnd_Prev
                │                        │
Frame N+1: TraceStart_Curr ──────── TraceEnd_Curr
```

This catches fast-moving weapons that might pass through thin enemies between frames.

**Critical:** Clear the "already hit" set at the START of each new attack, not at the end. If you clear at the end, combo attacks that flow seamlessly can miss the reset.

---

## Combo System and Input Buffering

Input buffering is essential for responsive Soulslike combat. Without it, players must time inputs frame-perfectly.

**How it works:**
1. Player presses attack during a combo window (set by Anim Notify)
2. ComboComponent stores the input: `bAttackBuffered = true`
3. When current attack's recovery begins (or combo branch Notify fires), check the buffer
4. If buffered, advance combo index and play next montage
5. If not buffered, combo resets to index 0

**Combo window timing:** The combo window should open ~60-70% through the current attack animation and close at ~90%. This gives the player a generous but not infinite window to chain attacks. Too tight feels unresponsive. Too loose removes the skill requirement.

**Heavy attack integration:** Heavy attacks typically don't chain into combos. They exist as standalone high-damage options. A light→light→heavy finisher is a common pattern — handle this by checking input type during the combo window.

---

## Stamina System

Stamina governs action economy. Implemented in StatsComponent alongside health.

**Key behaviors:**
- Each action has a flat stamina cost (defined in DataTable per weapon)
- Stamina regeneration pauses for a delay after any stamina-consuming action (typically 0.8-1.2 seconds)
- Regen rate is constant (not percentage-based) so low stamina doesn't mean slow recovery
- At zero stamina: attacks, dodges, and blocks are disabled. Sprinting stops.
- Stamina drain while blocking: continuous drain while holding block, with spike drain on absorbing a hit

**Tuning principle:** The player should be able to perform a full 3-hit combo + 1 dodge on a full stamina bar with ~10-20% remaining. This means they can be aggressive but can't infinite-chain attacks and dodges.

```
Full bar: 100 stamina
Light attack: ~15 each (45 for 3-hit combo)
Dodge: ~25
Remaining: ~30 (enough for 1 more action but not 2)
```

---

## Dodge and I-Frames

The DodgeComponent handles directional dodge rolls with invincibility.

**Implementation:**
1. On dodge input, check stamina and cooldown
2. Set CombatState to Dodging
3. Play dodge montage (with root motion for movement)
4. Start i-frame window (typically frames 3-12 of a 24-frame dodge at 30fps)
5. Set `bIsInvulnerable = true` on the component
6. Anim Notify ends i-frames → `bIsInvulnerable = false`
7. Dodge montage ends → return to Idle state

**Direction:** Dodge direction comes from movement input at the moment of dodge activation. If locked on, dodge is relative to the camera (backstep, sidestep left/right, forward roll). If not locked on, dodge is relative to movement direction.

**Cooldown:** A short cooldown (0.1-0.3 seconds) after dodge recovery prevents dodge spam. The cooldown should be short enough that the player doesn't feel restricted, long enough that they can't roll indefinitely.

**Damage system integration:** The DamageCalculator must check `DodgeComponent->IsInvulnerable()` before applying damage. If invulnerable, damage is zero and no hit reaction plays.

---

## Hit-Stop and Camera Shake

These two systems together create the "weight" that defines Soulslike combat feel.

### Hit-Stop
On successful hit, briefly pause the game (or just the attacker and target) for 2-4 frames.

**Implementation:** Use `UGameplayStatics::SetGlobalTimeDilation()` for a global pause, or set `CustomTimeDilation` on individual actors for a localized effect. Localized is better — it doesn't affect particle systems, music, or other actors.

```cpp
// On hit confirmed:
AttackerActor->CustomTimeDilation = 0.01f; // near-frozen
TargetActor->CustomTimeDilation = 0.01f;

// After 0.06-0.1 real seconds (2-3 frames at 30fps):
AttackerActor->CustomTimeDilation = 1.0f;
TargetActor->CustomTimeDilation = 1.0f;
```

Use a timer (real-time, not game-time) to restore normal speed.

### Camera Shake
Trigger a camera shake Blueprint on hit, scaled by damage dealt.

```cpp
// In CameraShakeManager or CombatComponent:
if (APlayerController* PC = GetWorld()->GetFirstPlayerController())
{
    PC->ClientStartCameraShake(LightHitShakeClass, DamageScale);
}
```

Create 2-3 camera shake assets: light hit, heavy hit, boss hit. Use perlin noise shake (not oscillation) for organic feel. Duration: 0.1-0.2 seconds. Amplitude scales with damage.

---

## Stagger and Poise

The stagger system creates tactical depth by rewarding aggressive play.

**Poise model:**
- Every enemy has a poise value (e.g., 100 for basic enemies, 300 for armored, 500+ for bosses)
- Each weapon hit deals stagger damage (defined in weapon DataTable, separate from HP damage)
- When accumulated stagger damage >= poise threshold, enemy enters Staggered state
- Stagger resets the poise meter to zero
- Poise partially regenerates over time if the enemy isn't being hit (3-5 second delay, then slow regen)

**Stagger state:** The enemy plays a stagger animation (looping idle-stagger or one-shot stumble), is unable to attack or move for 1.5-3 seconds, and takes increased damage (1.5x multiplier). This is the player's reward for sustained aggression.

**Boss poise:** Bosses should have much higher poise that doesn't reset per-phase. Instead, stagger windows on bosses are designed moments — reaching the threshold during a specific attack pattern triggers a unique stagger animation with a guaranteed punish window.

---

## Lock-On Targeting

The TargetingComponent provides soft lock-on camera behavior.

**Target acquisition:**
1. On lock-on input, sphere trace forward from camera in a cone (~30 degree half-angle, ~20m range)
2. Filter results to actors implementing a Targetable interface (or with a Targetable component)
3. Sort by angle from camera center (prefer center-screen targets)
4. Select the best candidate and store as CurrentTarget

**Camera behavior when locked on:**
- Camera rotates to keep the target in frame using a spring arm offset or direct rotation interpolation
- Player movement becomes relative to the target direction (strafe instead of free run)
- Dodge becomes directional relative to the target (sidestep, backstep, forward roll)

**Target switching:** On right stick flick (or keybind), find the next valid target in the flick direction relative to current target. Use dot product against the flick direction to score candidates.

**Target loss:** Break lock-on if: target dies, target moves beyond max range (~25m), line of sight is broken for more than 1-2 seconds, or player manually cancels.

---

## Weapon Data Architecture

Use a USTRUCT-based DataTable row for all weapon definitions.

```cpp
USTRUCT(BlueprintType)
struct FWeaponData : public FTableRowBase
{
    GENERATED_BODY()

    UPROPERTY(EditAnywhere) FName WeaponName;
    UPROPERTY(EditAnywhere) EWeaponType WeaponType;
    UPROPERTY(EditAnywhere) float BaseDamage;
    UPROPERTY(EditAnywhere) float AttackSpeed; // montage play rate multiplier
    UPROPERTY(EditAnywhere) float StaminaCostLight;
    UPROPERTY(EditAnywhere) float StaminaCostHeavy;
    UPROPERTY(EditAnywhere) float StaggerDamage;
    UPROPERTY(EditAnywhere) float Range;
    UPROPERTY(EditAnywhere) bool bCanParry;
    UPROPERTY(EditAnywhere) bool bCanBlock;
    UPROPERTY(EditAnywhere) TArray<TSoftObjectPtr<UAnimMontage>> ComboMontages;
    UPROPERTY(EditAnywhere) TSoftObjectPtr<UAnimMontage> HeavyMontage;
    UPROPERTY(EditAnywhere) TSoftObjectPtr<UStaticMesh> WeaponMesh;
    UPROPERTY(EditAnywhere) TSoftObjectPtr<USoundBase> HitSound;
    UPROPERTY(EditAnywhere) TSoftObjectPtr<USoundBase> SwingSound;
    UPROPERTY(EditAnywhere) EDamageType DamageType;
};
```

**Soft object pointers** (`TSoftObjectPtr`) prevent loading every weapon's assets into memory at once. Load on equip, unload on unequip.

**WeaponBase actor** reads its row from the DataTable on `Equip()` and caches the values. All combat systems query the equipped weapon's cached data — they never read the DataTable directly at runtime.

---

## Damage Pipeline

Damage flows through a predictable pipeline so every system gets its say:

```
1. Hit Detection (weapon trace confirms contact)
      ↓
2. I-Frame Check (DodgeComponent → if invulnerable, abort)
      ↓
3. Block Check (CombatComponent → if blocking and hit is from front, reduce/negate)
      ↓
4. Damage Calculation (base damage × weapon modifier × enemy resistance × critical)
      ↓
5. Apply Damage (StatsComponent → reduce health, broadcast OnHealthChanged)
      ↓
6. Apply Stagger (StaggerComponent → add stagger damage, check threshold)
      ↓
7. Hit Reaction (play hit react montage on target based on attack direction)
      ↓
8. Attacker Feedback (hit-stop, camera shake, SFX, VFX)
      ↓
9. Loot Check (if target died → roll loot table, spawn drops)
```

Centralizing this in a `UDamageCalculator` utility class (static functions) keeps the pipeline consistent regardless of who is hitting whom. Both player→enemy and enemy→player damage should flow through the same pipeline.

---

## Healing Systems

For roguelikes without consumable healing (health drops only):

**Drop mechanics:**
- Common enemies: 15-25% chance to drop a small health orb (restores 8-12% max HP)
- Elite enemies: guaranteed medium orb (20-30% max HP)
- Boss phase transitions: scatter 2-3 small orbs around the arena
- Healing shrines: rare, once-per-run, restore 40-60% max HP

**Implementation:** Health orbs are actors that move toward the player on overlap with a collection radius trigger. Use a short delay (0.3s) and lerp movement for satisfying pickup feel. Apply healing through StatsComponent's Heal() function which clamps to max health and broadcasts OnHealthChanged.

**Design rationale:** No flask/potion system means the player can't stockpile safety. Every heal comes from engagement with enemies, which keeps pressure on and prevents passive play.
