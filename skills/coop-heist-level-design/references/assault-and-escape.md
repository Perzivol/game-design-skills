# Loud: assaults, holds and the escape

When stealth is gone, the heist becomes an objective-driven siege. The gunfight is the means; the objective is still the point. A good loud level makes the crew choose where to stand, when to move, and how many bags are worth the risk.

## Wave rhythm

Payday's loud play runs on a cycle, and its music follows it:

1. **Control**: the alarm has gone; a lull to reposition and work objectives.
2. **Anticipation**: first responders arrive, then small numbers of heavier units. The next wave is coming.
3. **Assault**: the full wave.
4. Back to **control** when the wave is beaten, and round again until the heist ends.

The lesson for level design is the alternation. The lulls are when crews move loot, restart drills and relocate; the assaults are when they hold. Design the objectives to fit: long holds during assaults, movement between them. An early analysis of the first game makes the same point: hunker down while an objective completes during a wave, and move when you must get somewhere.

Some heists end on an assault that never stops, which works as a final push and is exhausting if it starts too early.

In Payday 3 a negotiation phase sits before the first assault: police arrive, and the crew can release hostages to buy time. It gives a failed stealth run a breath before the storm.

## Hold positions

Wherever a timed action sits (drill, hack, thermite, winch), the crew will defend it. Design that room on purpose.

- **Several approaches**, so the crew must cover more than one direction, and few enough that four players can manage: about two to four.
- **Cover that works both ways.** Starbreeze points out that the same objects hide players from detection in stealth and from bullets in loud.
- **Sightlines of mixed length** so different weapons have a place.
- **Height variation.** Starbreeze designed a drone-using special partly to make players look above and below the "headshot horizon" where they usually aim.
- **Room to spread out without losing each other.** The stated ideal is the crew grouped around the objective, covering each approach, close enough to help, and far enough apart not to be flanked together or caught by one grenade.
- **A reason to leave.** A drill that jams, a second task elsewhere, ammunition across the room. Otherwise the best tactic is to sit still.
- **An interruption budget.** When Starbreeze adapted a heist for a faster, more arcade mode, they removed a fuel-management step so the drill was interrupted less often and players were freer to move. Tune how often the hold demands attention.

## Enemy access

Loud spaces live or die on whether the enemy can reach the players.

- **The AI must be able to path to every place players can stand.** A spot the enemy cannot reach is an exploit, and testing for them takes a long time.
- **Spawn close enough** that enemies arrive in time to matter, and out of sight.
- **Several entry points per hold** (doors, windows, roof, stairs), with at least one the crew will forget.
- **Routes for a crowd.** Unlike stealth spaces, these must carry dozens of enemies. Check door widths and stair capacity with the navigation mesh visible.
- **Scripted arrivals** (a van, a helicopter, a breached wall) mark escalation better than a number going up.

Starbreeze used its first bank heist to tune enemy AI and spawning for the whole first game, which one of its creators credits as a reason that level feels so good. Pick one level as the reference and tune everything there.

## Special enemies

Specials exist to counter particular player habits. Design the space so each one has its moment.

| Special | Punishes | Needs from the level |
|---|---|---|
| Shield | Shooting only from the front | Room to flank |
| Heavy / dozer | Bunching up; weak sustained fire | Open space to charge through, and escape routes |
| Stealthy striker (cloaker) | Wandering off alone | Vents, corners and dark spots to appear from |
| Disabler (taser) | Standing in the open | Sightlines to players in cover |
| Sniper | Using open ground and windows | Distant perches with a visible tell |
| Medic | Ignoring priorities | Places to stand behind the front line |
| Drone operator | Looking only at head height | Vertical space |

In the cloaker's and dozer's case this is Starbreeze's own description: one punishes the loner, the other punishes a tight group, and a coordinated crew handles both.

Escalate over the heist. Party Powder ties the arrival of specials and heavy units to objectives completed and waves survived, so pressure tracks progress. Later Payday adds units that go after the objective or the hostages instead of the crew, which forces defenders to watch more than one thing.

## Hostages

Hostages give a loud heist a second resource besides ammunition.

- Trade them for time before the first assault, or for a captured teammate between waves.
- More hostages should cost more attention: they must be gathered, tied and kept out of the fight.
- Rescue units that target hostages make the crew defend a second position.
- Place civilians so that taking hostages is a choice with a cost, not a free action in the first room.

## Escape

The getaway should be a beat, not a walk to a marker.

- **Two or more exits, one chosen per run.** This changes the routing of the whole heist; crews cannot stack loot by a door they are not sure of.
- **Announce it at the right moment**: early enough to plan the haul, late enough to matter.
- **A holdout**: the transport is delayed and the crew must last until it comes.
- **Preplanned alternatives** with a risk attached. Party Powder offers a helicopter pick-up from a train that pays off if the crew can dodge the snipers.
- **Escape as its own short level.** Payday 2 sometimes follows a loud job with a separate escape mission when the first getaway is cut off.
- **Distance from the take to the exit sets the haul.** Check carry times per bag.

## Vehicles and moving objectives

A moving objective (escort the truck) is expensive and fragile. When Starbreeze could not move a truck along a bridge in a constrained project, they redesigned the heist as an ambush on a stopped convoy, drawing on two older heists, and found it suited faster play because the crew was no longer tied to the vehicle. If a moving piece is at risk, design a stationary version of the same fantasy.

## Difficulty, through the level

Higher difficulties in Payday 2 change the scenario as well as enemy numbers:

- new special types appear
- passageways are closed off
- turrets or other hazards arrive
- doors need drilling that were open before
- more loot is required

Reserve at least one visible change to the level for each difficulty step, so players can see that the place itself is harder.

## Tuning order, late in production

Once the flow is locked: timers on drills and hacks, spawner rates and positions, objective reminders, waypoints, payouts. Large changes to objectives or voice lines get harder the further along the heist is, so settle the flow early.

## Checklist

- For each hold: how many approaches, and can four players cover them?
- Any standing spot the enemy cannot reach?
- Where do enemies spawn relative to the crew, and can it be seen?
- What makes the crew leave cover?
- What happens in the lull?
- Does each special have a place to do its job?
- Carry time per bag to each exit?
- What changes about the level on the hardest setting?
