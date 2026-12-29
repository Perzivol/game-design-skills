# Social spaces

IO Interactive level designer Mette Podenphant Andersen described this framework at GDC 2019. It began with an observation: reviews of Sapienza, the series' most praised level, mostly described how it felt to be in the town, and hardly mentioned the mission. Her question changed from "how do you make a great level" to "how do you design believable everyday life".

Two borrowed ideas sit underneath:

- **Social capital** (Pierre Bourdieu): the right appearance and behaviour buys acceptance in one group and rejection in another. A disguise is capital for a particular space.
- **Front stage and back stage** (Erving Goffman): people behave one way where the public can see and another way behind the scenes. Levels have a front and a back, and crossing from one to the other is the thrill.

The point for a designer: you are designing rules of behaviour, and players follow most of them without noticing, because the space looks like a kind of place they already know.

## The six kinds of space

| Space | The player may be here | Enforcers | What it is for | Examples |
|---|---|---|---|---|
| **Public** | Yes, as themselves | None | Breathing, observing, getting bearings. Usually where the level starts. | Town square, street, lobby, stands |
| **Public with a purpose** | Yes | None | Quietly suggests an action or sets up an opportunity. No danger. | An alley with a useful pipe; the spot where a late employee hurries past |
| **Public with rules** | Yes, if they behave | People who tell you off | Uses a familiar setting to teach that spaces have rules, safely. | A church, a shop counter you must not go behind |
| **Private** | No, but lightly watched | Few | Trespassing that invites sneaking. Also a breather between tenser areas. | A private alley, a garden, a back corridor |
| **Professional** | Only looking like staff | Colleagues | The space itself tells you which uniform belongs. | Kitchen, morgue, pit garage, security office |
| **Personal** | Almost no one | Bodyguards, the target | Where the level tells you who the target is. An endgame. | The target's bedroom, a hidden lab |

Guidance from the talk and its coverage:

- **Personal spaces are rare, and should be.** Too many and they stop feeling special.
- **Public spaces flow into one another.** The player can keep moving through open ground while working out an approach; off-limits areas multiply the further off the main path they go.
- **Players can be kept engaged without trespassing.** This was the lesson taken into Hitman 2, whose levels have noticeably larger public areas (Miami, Mumbai).
- **Budget for the back.** Give backstage areas their own art, so that getting there feels like finding something.
- **Use the whole palette.** A level built almost entirely from hostile space uses half the tools. Colorado in Hitman (2016) drops the player straight into a militia compound; it is hard to tell where one may stand, and it had the lowest Metacritic score of that game's levels.

## Mapping a level

1. Draw the plan.
2. Colour every room by kind. In the layout spec, use the zones `public`, `public_purpose`, `public_rule`, `private`, `professional`, `personal`.
3. Look at it from above. The overhead picture is a fair preview of how the level feels: a map that is mostly hot colours plays as oppressive.
4. Check the sequence along the obvious route: does the player get calm, purpose and rules before they meet trespassing?
5. Check adjacency: is there a lighter space next to each tense one, to retreat into?

The lint tool reports floor area by zone and warns when less than about 30% is free to walk. That threshold is this skill's rule of thumb, not IO's; use it to start a conversation about the map.

## Making each kind read

The player must know which kind of space they are in without an interface telling them.

- **Public**: open, bright, crowded, dressed for visitors. Signs, queues, music.
- **Public with rules**: a familiar institution with a visible authority figure: a priest, a shopkeeper, a receptionist.
- **Private**: a threshold. A rope, a gate, a "staff only" sign, a change of flooring, fewer people.
- **Professional**: function over finish. Bare walls, equipment, uniforms on hooks, nobody dressed as a guest.
- **Personal**: quiet, enclosed, expensive or strange, full of things that belong to one person.

Thresholds deserve care. The moment of stepping from front to back is what the genre is about, so make each one legible: a guard who glances up, a door that needs a card, a sign in the staff's language.

## Varying the mix between levels

Think of levels as a sequence and change the balance from one to the next: a wide-open daytime festival, then a dark compact house, then a fortress with almost no safe ground. A fortress level works as a change of pace; a whole game of them wears players down.
