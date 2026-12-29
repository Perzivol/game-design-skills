# Stealth and loud

## Two games in one building

Starbreeze's franchise director puts it plainly: a heist playable both ways is effectively two games, especially with different objectives in each mode. The level script grows with every difference between them, and so do scope, time and voice-over budget. Decisions made here are the biggest cost drivers of a heist.

What each mode asks of the same space:

| | Stealth | Loud |
|---|---|---|
| Enemy | One guard type and cameras. Obstacles to avoid or remove, with no combat threat until alerted. | Many enemy types in numbers, arriving in waves |
| Space | Hiding places, sightline breaks, routes round patrols; can be cramped | Cover, flanks, room for dozens of enemies, several approaches to every hold point |
| Routes | Vents, crawlspaces, windows: sized for players only | Corridors and doors the enemy can path through from spawn points |
| Tempo | Player-set; observation and timing | Game-set; waves and timers |
| Objectives | Find, sneak, pick, hack quietly | Drill, defend, hold, carry under fire |
| Failure | Detection, which becomes a transition | Going down, running out of time or ammunition |

Starbreeze deliberately keeps stealth enemies to one type and spends variety on loud enemies and on the level, because every enemy type multiplies implementation cost. When the alarm goes, the guard's stealth behaviour is replaced by a different combat behaviour: two enemies in one body.

The Murky Station team used the fact that the level was stealth only to build vents and under-train crawlspaces that never had to fit forty police. In a mixed heist, mark which spaces are stealth-only routes and make sure nothing essential to the loud flow depends on them.

## Transitions

In a mixed heist the alarm changes the objectives. The more of the quiet progress the crew has made, the more of it should count.

Payday 2's Big Bank shows the pattern. Quietly, the crew starts a time lock on a security gate (getting the code from a server room or, failing that, a staff computer), then opens the vault. If they are detected before starting the time lock, the loud flow has them rewire it under fire while a huge drill is delivered through the skylight. If they are detected after the gate is open, the flow skips ahead to the drill delivery.

Design the transition as a table:

| Stealth breaks during... | Progress kept | Loud objective that replaces the rest |
|---|---|---|
| Casing | None | Full loud flow from the front door |
| Keycard search | Cameras stay disabled if already done | Drill the door the keycard would have opened |
| Vault opening | Vault lobby stays open | Finish the opening under assault |
| Hauling | Bags already secured count | Fight to the exit; second exit opens |

Then design the thirty seconds after detection, which is the moment players remember:

- Somewhere to fall back to and regroup, close to wherever stealth is likely to break.
- A change in light and sound that announces the new phase.
- A short grace period before the first wave, so loadouts chosen for stealth are not an instant loss.
- A first loud objective that is clear and nearby.

A hybrid often plays best as "quiet for as long as you can": Delivery Charge's designer notes his heist works well played part in stealth and the rest loud, with a randomized escape giving the loud half more to do.

## Shades of trespass

Later Payday design softened the cliff between "unseen" and "alarm". Payday 3 divides each map into three kinds of area and adds phases between quiet and loud.

**Areas**

- **Public**: unmasked players are ignored by everyone.
- **Private**: civilians ignore an unmasked player; guards and cameras do not. A guard who catches the player walks them back to the public area, which is a setback and also an opening (a teammate can use the distraction, and the escorting guard can be pickpocketed).
- **Secure**: anyone seen here is in trouble at once.

**Phases**

- **Stealth**: nobody suspects anything.
- **Search**: guards are suspicious and hunting; being caught now means detention, not escort.
- **Negotiation**: police have arrived; hostages can be traded for time before the first assault.
- **Assault**: waves, with lulls.

The level design consequence: zone the map so there is real play in the public and private areas, where casing happens. Starbreeze removed walls from a legacy bank heist when bringing it to Payday 3 specifically to make the stealth play better. The lint tool's zones `public`, `private` and `secure` match these areas.

This is the same idea as the social spaces of assassination sandboxes: a believable place has a front and a back, and the player should spend time on both sides of the line.

## Casing

The quiet opening where the crew looks the place over without committing.

- A vantage at the spawn, ideally elevated. Party Powder's overlook was the art team's suggestion and replaced a ground-level start.
- Things worth spotting: camera positions, the guard with the keycard, which door is open today, where the vault is this time.
- Marking: let observers tag guards for the team. It gives a spotter a job and makes information a shared resource.
- Several spawn or approach points change the whole opening. Party Powder has four; its designer notes this made stealth harder to balance and, in hindsight, wanted an extra step for getting inside (an alarm to switch off or power to reroute).

## Loot and hauling

Carrying slows players and occupies their hands, so the route from the take to the exit is a design problem of its own.

- Measure carry time per bag for each exit. The lint tool reports this.
- Shorten it with things players unlock as they go: windows that open, doors that open only from the inside, a zipline, a chute, a mid-level drop point (in Payday 3, a preplanning purchase).
- Throwing bags across gaps and down floors turns hauling into teamwork.
- More bags than required is the classic risk-and-reward choice. Put the optional loot further in or behind one more lock.
- Loot with a twist (it degrades in heat, it is heavy, it is fragile) changes routing without new geometry.
- In stealth, hauling past patrols is the second puzzle. In loud, it is a running fight; give the route cover at intervals.

## Which mode suits which project

- **No combat AI worth the name**: stealth only, with alarm meaning fail or a short escape.
- **No stealth systems worth the name**: loud only, with a brief casing phase for flavour and choice of entry.
- **Tiny team, short schedule**: stealth only is cheaper per minute of play. Loud needs enemy AI, spawning, pathing and performance work at scale.
- **Solo or sequential play**: stealth with a timer or a pursuing threat gives tension without waves.
