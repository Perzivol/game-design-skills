---
name: "game-design-core"
description: "Use when designing, reviewing or cutting game systems - core loop, meaningful choices, balance, difficulty, progression, onboarding, game feel, feature scope or playtest plans, for a game of any genre."
---

# Game design core

Use this to design a system, judge an idea, find why something is not fun, or plan a playtest. For the layout of a map or mission, use a level design skill instead.

These are working rules, not laws. The person making the game decides its direction. When a rule here conflicts with what they want, say so once with the reason, then help them do what they chose. Say which claims come from a playtest and which are guesses.

## Start here

Answer these before proposing anything:

1. What is the game about, in one sentence?
2. What should the player feel in this moment?
3. What does the player decide, and what makes that decision hard?
4. What already exists in the game that this touches?
5. How will we know it works?

Then propose the smallest version that can be played and tested.

## Three nested loops

| Loop | Question | Test |
|---|---|---|
| Moment to moment (seconds) | What does the player do over and over? | Is it enjoyable with no rewards or unlocks? |
| Session (minutes) | What is one battle or mission? | Is there a natural pause and a reason to play one more? |
| Long term (hours) | What builds up across sessions? | Does it change how you play, not only the numbers? |

Each loop should feed the next. If the first loop is dull, progression will not save it.

Write out the moment-to-moment loop as steps for this genre. In an action game it may be read the threat, commit, react, recover; in a strategy game, read the situation, give the order, watch, adjust; in a puzzle game, look, guess, try, learn. Check that every step is clear and quick: can the player see what matters, act without fighting the controls, and tell whether it worked?

## Meaningful decisions

A good choice has:

- **No dominant option.** If one is always best, it is not a choice.
- **Value that depends on the situation.** The right answer changes with range, enemy type, terrain or timing.
- **Some uncertainty,** but enough information to reason with.
- **A cost.** Choosing it gives something up.
- **Consequences that last** at least a while.

Checks: could two good players argue for different answers? Do experienced players choose differently in different situations? If not, change what the options do before changing their numbers.

## Depth, not complexity

Complexity is how much there is to learn. Depth is how many interesting decisions come out of it.

- Remove one system in your head. If the game is no worse, it was complexity.
- Prefer a few simple rules that interact over many separate ones.
- Aim for easy to start, hard to master.
- Before adding a unit, ability or resource, name the decision it creates that did not exist before.

## Work backward from the feeling (MDA)

1. **Aesthetics:** the feeling, such as tension, dread or triumph.
2. **Dynamics:** the behaviour that creates it, such as hiding, bluffing or committing reserves.
3. **Mechanics:** the rules that encourage that behaviour.

Example: to make the player feel hunted, they must be unsure where the enemy is and pay a price for looking. So searching gives away your own position.

Kinds of fun to choose from: sensation, fantasy, narrative, challenge, fellowship, discovery, expression, submission (an easy pastime). Pick two or three and serve them well.

## Risk and reward

- Risk should be chosen, not forced.
- Show the stakes before the choice.
- Keep a safe, slower option.
- Near misses and narrow escapes are memorable. Make them visible.

## Feedback loops and comebacks

- **Snowball:** success makes the next success easier. It ends games decisively but can settle them too early.
- **Balancing:** the leader faces more pressure. It keeps games close but can make skill feel pointless.

Find which ones a system has. A common shape is an early advantage worth having, a middle where the trailing side still has real options, and an end that finishes quickly once it is decided. Long, already-lost battles need a way out, such as retreat.

## Balance

- Aim for different strengths and clear counters, not equal numbers.
- Every strong option needs a situation where it is wrong.
- Look for the option players always or never use. That is the first thing to fix.
- Change one thing at a time and write down what you expected.
- If repeated number changes do not help, the rule is the problem.
- For combat units, compare cost, time to kill, effective range, and what each one beats and loses to.

## Difficulty and failure

- Players want to feel skilled. Raise difficulty by asking for better decisions, not only by raising enemy health.
- After a loss, the player should know why and want to try again.
- Keep the time from losing to trying again short.
- If losses are permanent, make the danger visible beforehand and offer a way to save something.
- Hidden help for a struggling player can feel like cheating. Prefer difficulty settings the player can see.

## Friction

Keep friction that creates decisions: reload windows, limited ammunition, travel time, committing to a course. Remove friction that does not: extra clicks, hunting through menus, waiting with nothing to decide, orders that fail silently.

## Teaching

- Introduce one idea at a time, safely, then test it, then combine it with others.
- Teach when it is needed, not all at the start.
- Let the situation require the new skill.
- Use short text where it helps. Strategy games often need some; it should support play, not replace it.
- If players keep missing something, fix the design or the display before adding more explanation.

## Game feel

Layer feedback on important actions: a clear start, a strong impact, sound, camera response, a visible result. Scale it to importance. In a large battle, effects must not hide information, so the most important event should stand out and minor ones stay quiet. Offer settings for screen shake and flashing.

In games where the player gives orders, those need feedback too: an immediate acknowledgement, a visible plan, and a clear signal when the order finishes or cannot be done.

## Scope

For each proposed feature:

1. Does it improve the core loop?
2. What do we cut or delay to make time for it?
3. Would players miss it if it were not there?

Name the three things players should remember, and give them most of the effort. Keep the game playable at every stage. A few finished features beat many half-finished ones. Many players stop early, so put strong material near the start.

## Progression and retention

- Unlocks should add new ways to play, not repair a dull start.
- Test: is it still fun with everything unlocked?
- Every income needs something worth spending it on.
- Bring players back because they want to play, not through streaks or fear of missing out.

## Playtesting

Plan:

- One to three questions, such as "Do players notice the flank attack before it lands?"
- What result would change the design
- What to record: time to first meaningful action, losses, unused options, pauses, where they stop

Run:

- Use people who have not seen the game. Watch and take notes. Do not explain or defend.
- Afterwards ask what they were trying to do, what confused them, and what they remember.

Read the results:

- Trust what players did and felt. Treat their suggested fixes as clues.
- The same problem from several people is a design problem.
- Automated tests and an AI's opinion can find broken rules. They cannot show that something is fun.

## Reviewing a design

Report in this order, most serious first:

1. Is the core loop stated and proven, or only assumed?
2. Is there a dominant option or a useless one?
3. Which systems could be removed?
4. What must a new player understand, and how do they learn it?
5. What happens to the player who is losing?
6. What is the riskiest assumption, and what is the cheapest test of it?

For each problem give what the player would experience, why it happens, and one recommended change.

## Minimum design note

- Core loop, in one paragraph
- Intended feeling, in one sentence
- Who it is for
- The new decision this creates, and its trade-offs
- What it replaces or delays
- Risks, and how to test them
- What success looks like

Update it after each playtest.

## Credit

Adapted from the "game-design-core" skill by Vibeship (https://github.com/vibeforge1111/vibeship-spawner-skills), converted by omer-metin (https://github.com/omer-metin/skills-for-antigravity). Licensed under Apache License 2.0, https://www.apache.org/licenses/LICENSE-2.0. Modified: merged its reference files into one, removed the persona, unsourced statistics and pattern-matching rules, and added notes for several genres.