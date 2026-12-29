# Heist structure

## The fantasy

A heist level sells a specific criminal fantasy, and the level's job is to deliver that feeling. Starbreeze's level designers talk about starting from the feeling or the location:

- "Grabbing the loot under the nose of the cops", with a scene borrowed from crime films and television: a sealed-off block seen from a dark alley.
- Reaching the place nobody is meant to reach: the vault, the server room, the evidence locker.
- The ambush: stopping a convoy on a bridge.
- The one that goes wrong: holding a room while the drill grinds.

State the fantasy in one sentence, name the take, and name the mood reference. Party Powder's designer began with a recent superhero film's reds and blacks, found it too dark, and moved to the look of David Fincher's films and The Wire.

Franchise veterans also describe a heist simply as the sum of its purpose: a contact gives the crew a job, and what the job asks for defines the level.

## Beats of a heist

This is the classic shape, as a planning aid (the names are this skill's, not a studio's):

| Beat | What happens | Design job |
|---|---|---|
| **Case** | Arrive, observe, agree a plan | Overlook, readable patrols, visible objectives, places to walk unmasked |
| **Breach** | Cross the perimeter | Several entry points, one of them obvious |
| **Infiltrate** | Reach the secure core | Rings of security, keys and codes, parallel tasks |
| **The take** | Open the thing | A timed action that can be interrupted: drill, hack, thermite, code |
| **Complication** | Something changes | Alarm, a random event, a second objective, a late delivery |
| **Haul** | Move the loot | Carry routes, shortcuts, a drop point, risk against number of bags |
| **Getaway** | Leave | One of several exits, sometimes a holdout until transport arrives |

In stealth the complication is optional. In loud play it is the heart of the level.

## Length

Murky Station's numbers are a good template for a small heist:

- 10 to 15 minutes total on a first run
- sub-goals of about 2 minutes each
- practised players cut those times by a third, sometimes by half

So a heist with six two-minute objectives is a six-to-eight-minute level for experienced crews. Decide which run you are designing for. A quick-to-execute heist can still reward players who take the time to explore every corner; Party Powder was built on that idea.

## Objective graph

List objectives with what each needs, what it unlocks, and whether it can run alongside others.

| # | Objective | Needs | Unlocks | Parallel with | Min players | Stealth version | Loud version |
|---|---|---|---|---|---|---|---|
| 1 | Find the keycard | - | 3 | 2 | 1 | Search three offices | Take it from the manager at gunpoint |
| 2 | Disable cameras | - | - | 1 | 1 | Reach security room | Not needed |
| 3 | Open the vault | 1 | 4 | - | 1 | Keycard and code | Drill, 3 minutes, defend |
| 4 | Bag the loot | 3 | 5 | - | all | Same | Same |
| 5 | Escape | 4 | end | - | all | Walk out to the van | Hold until the van arrives |

Guidance from the Payday 2 team:

- **Non-linear objectives.** Let several objectives be worked at once or in any order. In Murky Station players could search for keys, check train cars, mark guards from the overpass and secure extra loot all at the same time.
- **Everyone contributes.** Check the graph for stretches where only one player has anything to do.
- **Keep the main objective simple.** Players dropping in mid-run need to understand it immediately.

Check the graph for a single strand (a queue of objectives one player can do while three watch) and split it.

Later Payday 3 heists moved further this way: Delivery Charge's designer deliberately made the main objective less complex and built the randomization and player choice around it, to make the heist feel less on rails.

## Crew roles and lanes

If the game has roles or classes, give each a lane through the graph:

- **Infiltrator / inside man**: goes where others cannot, opens doors from inside, pockets keys.
- **Tech / hacker**: cameras, doors, alarms, usually from a fixed spot that needs protecting.
- **Safecracker / drill**: the timed action at the take.
- **Overwatch / spotter**: marks guards, calls patrols, covers the escape.
- **Muscle / hauler**: carries, controls civilians, holds the line.
- **Driver**: the escape, and sometimes a second vehicle objective.

Make lanes depend on one another across space (the hacker's door is the infiltrator's route; the spotter's call is the hauler's window), so that roles talk to each other. Starbreeze's own class-based heist mode avoids forcing a team composition: any mix can finish, and a missing role is felt, not fatal. Follow that unless roles are the game's whole premise.

If roles are played in sequence by one player or asynchronously, each lane becomes a phase, and the dependencies become things the earlier phase sets up for the later one. Lay the level out so each lane crosses the others' spaces at a moment the player will recognise.

## Preplanning and modifiers

Payday lets crews buy changes before the job: an extra entry, a different escape, a loot drop point, a spotter. Payday 3's Delivery Charge turned these into heist-changing options, among them arriving by boat (which also becomes the extraction), running the job when the depot is full (more loot, more alert guards, drones), a temperature-sensitive loot type, and driving an armoured truck out. A random late-night delivery can also arrive during a quiet run.

For a level designer these are cheap replay value: each is a small scripted variant layered on one layout. Design the layout with spare entrances and exits so there is room for them.

## The pretend playtest

Before scripting, with only a blockout:

1. One person plays the contact and reads objectives aloud.
2. The others walk the space, pretending to do each task and waiting the intended time.
3. Call out imagined events: "van arrives up top", "guard at the far door".
4. Note where people get bored, lost, bunched up, or far from the action.

Even with no systems this tells you whether an escape location is interesting, whether objectives are too far apart, and whether four people have enough to do. Floating debug text in the level is enough for a second round. Build a system only once an idea has survived this.

## A good small heist, in outline

- One building, an outer safe zone with an overlook, two or three rings.
- Four to six objectives, at least two of them parallel.
- One timed action at the take.
- Three or four things randomized, including the exit.
- Three entries, two exits.
- Ten minutes on a first run.
