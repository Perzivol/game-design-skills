# Population and security

## Making life

Andersen describes the level designer's job, apart from building the space, as making life: staging "drama situations", a notion borrowed from theatre. The crowd is the level's cover, its information source and its obstacle all at once.

- **Every NPC has a purpose and a place that makes sense.** A chef in the kitchen, a florist arguing about a delivery at the gate. If you cannot say why someone is standing there, remove them.
- **Small scenes carry information.** Two people talking can reveal a routine, a code, a grudge, a way in. Write these as beats the player overhears.
- **Density is a choice per level.** A packed festival and a sleepy town are both right. Sapienza's town was kept deliberately uncrowded for a siesta mood, and its designers found the breathing room was one of the things that worked best.
- **Named minor characters** (the late new hire, the blackmailer, the rival) make a place feel inhabited and give later missions something to use.

### Population layers

| Layer | Behaviour | Cost | Role |
|---|---|---|---|
| Crowd | Stands, mills, reacts as a mass | Low per head | Cover, atmosphere, witnesses |
| Workers | Short loops between two to four stations | Medium | Disguise sources, obstacles, believability |
| Security | Posts and patrols | Medium | The puzzle |
| Enforcers | Like workers or security, and see through one disguise | Medium, high tuning cost | Difficulty |
| Story characters | Scripted scenes and dialogue | High | Opportunities, information |
| Targets | Full loops with reactions to lures | Highest | The objective |

Build from the bottom up and put the expensive behaviour where the player will look.

## Security

Three kinds of observer, each with a different job:

- **Static posts** define thresholds: the guard at the rope, the receptionist at the desk. They tell the player where a zone begins.
- **Patrols** create timing windows in private and professional space.
- **Enforcers** stop a disguise from being a master key.

Also consider cameras (which create a second objective: the recording), locked doors, and frisk points at entrances (which make smuggling a tool an interesting problem with several solutions: a fence gap, a dead drop, a staff entrance).

### Enforcers

IO adds enforcers late, once the mission is being playtested in depth, and adjusts each one's position and the direction they face many times so the result is difficult in an enjoyable way.

- Place them at thresholds that should need thought, not along the main thoroughfare.
- Give each one a way round: a second door, a distraction, a blend spot, a moment when they turn away.
- An enforcer facing a doorway is a wall. An enforcer facing sideways to it is a timing puzzle.
- Tune one at a time, then play the whole route.

### Micro stealth moments

Between the big ideas, scatter small, classic stealth problems. IO carried this craft over from the more linear Hitman: Absolution.

- a guard in front of a door, and a generator nearby to tamper with
- a technician who must leave a console for a moment
- a locked room with an open window above head height
- two people chatting in the only corridor
- a camera covering the stairwell, and its junction box round the corner

Each has two or three solutions: distract, go round, get a disguise, wait. Use the room-scale ideas in `stealth-space.md` to balance them.

## Witnesses and consequences

- Killing in public needs to be hard because of who is watching, so that the act requires preparation even though means are everywhere.
- Accidents should attract less suspicion than obvious violence. That rewards the elaborate route.
- A found body should change the level a little (guards investigate, the target is moved to a safe room) and still leave it winnable. A lockdown that the player can exploit is better than a fail state.
- A panicked target fleeing to a predictable safe room is itself an opportunity.

## Tuning difficulty

Too easy:
- A target is alone for a long stretch of the loop.
- One disguise opens everything and is found near the start.
- A sightline gives a sniper a free shot. The challenge of a sniper kill should be luring the target into view, not waiting for them to wander there.

Too hard:
- The player has nowhere to stand and watch.
- Enforcers cover every approach to a key door.
- The only route to a disguise passes its own enforcer.
- A long wait is unavoidable.

Change one thing at a time and replay the full run. The more times the level is started before release, the better it gets.

## Performance and the illusion of a crowd

Hundreds of simulated people is a large-studio feature. Smaller projects can keep the effect:

- Compact the level (the snail house exists partly so a believable venue fits in a footprint that runs well).
- Use a static or lightly animated crowd in public spaces, with full behaviour only for workers, security and story characters.
- Concentrate people at landmarks and thin them out elsewhere.
- Let sound do some of the work: a crowd heard through a wall counts.
