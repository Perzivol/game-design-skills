# Designing space for stealth

This is the room-scale theory behind stealth levels, drawn from Randy Smith's GDC 2006 talk on stealth level building (as summarised by Robert Yang) and from interviews with stealth level designers. It applies to guards-and-shadows stealth and, with different vocabulary, to social stealth and heists.

## The three states

A stealth game has three player states: **undetected**, **being hunted**, and **caught**. Players spend most of their time undetected, watching from somewhere safe and planning. The pleasure of the genre is in the narrow band between success and failure, so design to keep players in the first two states and to make the second one long and interesting.

Three consequences:

1. **Provide and show a path that can be done without being seen.** The player needs to believe a clean route exists before they will commit to a plan. Otherwise they sit in a corner.
2. **Use the level to stabilise a player who is failing.** A place to break line of sight and recover keeps the tension going where a reload would end it.
3. **Avoid instant failure.** Detection that ends the attempt removes the hunted state, which is the best part.

## Valence: what each element does for the sneaking player

Mark every element of a room as helping stealth (+) or hurting it (-):

| Dimension | Helps (+) | Hurts (-) |
|---|---|---|
| Opacity | Vantage points where the room can be scouted | Blind corners and obstructions |
| Concealment | Shadow, foliage, crowds, a valid disguise | Bright open floor |
| Noise | Carpet, grass | Metal, gravel, water (make noisy floors visible from a distance) |
| Territory | Guards who periodically turn or walk away | A fixed stare that never yields |
| Privacy | Bedrooms, closets, storerooms: few visitors | Halls, courtyards: watched and patrolled |

Two kinds of cover:

- **Soft cover** blocks the observers' sight but not the player's: shadow, bushes, a crowd.
- **Hard cover** blocks everyone's sight: walls and corners. Safe, but the player is blind behind it.

And two durations:

- **Long cover**: the player can stay indefinitely. Observation posts.
- **Short cover**: safe until the patrol comes round. These create timing.

A **ring** (cover the player can circle while a guard circles the other way) is the most useful recovery shape. Put one wherever a chase is likely.

## Balancing a room

Draw the player's possible paths by connecting the (+) spots while avoiding the (-) ones. Assume a weak player with no tools. Then:

- Too easy from this entrance: add a (-) or remove a (+).
- Too hard: the reverse.
- Check that at least one clean path exists.
- Fewer routes with tighter timing means less room to improvise. Decide how strict you want this room to be.

In practice, build the room by feel, play it, then do the balancing pass. The value of the vocabulary is that a team can discuss why a room fails.

## Between rooms

- **Alternate.** A hostile space, then a recovery space, then a hostile one. Two hostile spaces joined directly send a fleeing player from one alarm into the next; put a buffer with a ring or a hiding place between them.
- **Orbits.** Surround a guarded core with safer spaces that overlook it. Players circle the core gathering information before they go in. Leave at least one weak point in each ring of security.
- **Loops, not dead ends.** Real floor plans are full of dead ends. Open them up so that a spotted player always has somewhere to go.
- **The player who breaks in should also be able to get out.** Check the exit route with the alarm raised.

## Readable observers

Stealth is a game of information. The player has to be able to learn positions, routes, facing and timing by watching.

- Patrols should be learnable in one or two cycles. Short loops with several stopping points cover space more evenly than long ones.
- Guards should periodically give up territory: look away, walk on, pause somewhere else.
- Avoid stacking. Count how many observers can end up in one place at once and reduce it.
- Avoid chain reactions, where dealing with one guard exposes the player to the next, and the next.
- Waiting is not gameplay. If the only correct move is to stand still for a minute, shorten the loop or add a way to cause a distraction.

## What culture tells the player

Architecture carries expectations that players use without thinking: servants' corridors run behind grand rooms, the owner's rooms are high and deep in the building, kitchens connect to side entrances, staff areas are plain and public areas are dressed. Honour those expectations and the layout becomes a puzzle the player can reason about. Break them deliberately to say something (an owner so powerful the house has no walls).

The boundary between public and private is what gives sneaking its charge. Dress each side so the player always knows which side they are on.
