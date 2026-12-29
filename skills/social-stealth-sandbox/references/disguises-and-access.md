# Disguises and the access ladder

A disguise is a key that the player wears, and each one opens a set of spaces. The set of disguises and what each opens is the level's progression system, so design it as carefully as a lock-and-key chain in any other game.

## Building the ladder

IO's stated approach, early in a level's design:

1. **List who would really work here.** Waiters, cleaners, mechanics, technicians, doctors, security, private bodyguards, performers, press.
2. **Pick the ones that make good disguises**: distinct silhouettes, believable reasons to be in interesting places.
3. **Layer the access.** Decide what each one opens and in what order the tiers stack.
4. **Decide how early the player meets each.** If the first uniform the player finds is the best one, every lower tier is wasted gameplay.

A workable shape for a tier list:

| Tier | Who | Opens | Typically found |
|---|---|---|---|
| 0 | Yourself (guest, tourist) | Public spaces | At the start |
| 1 | General staff (waiter, cleaner, crew) | Professional spaces: kitchens, service corridors, staff rooms | Lightly guarded back areas |
| 2 | Specialist staff (technician, medic, team mechanic) | One specific area each | Inside tier 1 space |
| 3 | Security | Most restricted areas, carrying weapons openly | Inside tier 1-2 space, in pairs or watched |
| 4 | Elite or personal (bodyguard, a named individual) | The target's personal space | Deep, rare, sometimes unique |

Not every level needs five tiers. Three is plenty for a small one.

## Shaping the ladder

- **Each tier is earned by trespassing slightly beyond the last.** To get the staff uniform the player slips into a staff area; dressed as staff, they can reach where security can be isolated.
- **Sideways keys add variety.** Specialist disguises that each open one area (a team's garage, a lab, backstage) give several branches where a pure ladder gives one. In Miami every racing team's paddock needs that team's colours.
- **Unique disguises are stories.** A named person the target is expecting (a therapist, a tattooist, a mascot) is both a disguise and an opportunity.
- **Tiers inside a fortress climb with the building.** In Miami's corporate building anyone can enter the lobby and showroom, a technician's uniform is needed a floor up, and a guard's for the top. The player feels progress as a change of floor.
- **A restrictive level needs a teaching space.** When a level gates doors by disguise more strictly than usual, give the player an early, low-risk area where they learn the rule.
- **The plain-clothes run should stay possible.** IO found that very little special work was needed for players to finish levels without any disguise: a well-perforated level has routes for it. Check that at least one exists.

## Access matrix

Fill this in for every level. Rows are disguises, columns are zones.

| Disguise | Public | Kitchen | Staff corridors | Security room | Upper floor | Target's rooms | Seen through by |
|---|---|---|---|---|---|---|---|
| Guest | free | trespass | trespass | hostile | trespass | hostile | n/a |
| Waiter | free | free | free | trespass | free | trespass | head waiter |
| Guard | free | free | free | free | free | trespass | guard captain |
| Bodyguard | free | free | free | free | free | free | the other bodyguard |

Read it for problems:

- A row identical to the one above it: that disguise adds nothing.
- A row that is free everywhere and easy to get: the level is solved in one step.
- A column no disguise opens: is that intended (a no-disguise-works zone that demands sneaking)?
- A zone only one disguise opens, with one source for that disguise: a chokepoint. Add a second source or a second way in.

In the layout spec, give each room a `tier` and mark where each tier's disguise is found with `grants`. The lint tool reports how much trespassing each one costs to reach and warns when a tier has no source or the top tier sits beside the start.

## Rules the game must decide

These are system rules, and level design depends on the answers. Settle them before building.

- **Who sees through a disguise?** In the Hitman games it is specific people of the same profession (enforcers), who are marked for the player. Alternatives: anyone at close range, or nobody.
- **How is suspicion shown?** The player needs to see it building in time to walk away.
- **What is trespassing and what is hostile?** A gentle tier (you are asked to leave) and a severe one (guards attack) give levels two shades of restricted space to work with.
- **What counts as an illegal action**, and which disguises may carry which items openly?
- **Where can a disguise be obtained?** From a person the player overpowers, or also from a locker or laundry bag. Loose disguises make access gentler.
- **What happens to the previous owner?** A body to hide is a problem that creates more gameplay.
- **Are there places to blend in?** Sweeping, tending bar, leaning on a rail. These let a disguised player stand under an enforcer's gaze, and they double as observation posts.

## Without a disguise system

The same structure works with other keys: keycards, hacked credentials, stolen invitations, a cover identity, time of day. What matters is the shape. Access comes in layers, each layer is obtained inside the one before, and the best key is not available at the door.
