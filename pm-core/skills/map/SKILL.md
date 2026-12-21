---
name: map
description: "Find the way through work that is too big or too foggy for one spec: name the destination, list the decisions between here and there, and settle them across sessions until the pieces are clear. Use when the user says \"map this\", \"wayfinder\", \"chart it\" or \"work the map\", when a map already exists for the work, or when shaping turns up several unknowns that hang on each other. Large work with nothing left to decide doesn't need one."
---

# Map

A map holds decisions, not builds. It is done when nothing is left to decide and the work is a list of pieces. Wanting to start building usually means you have reached that point for at least one piece.

It is one committed file, `docs/maps/<effort>/map.md`, so any session on any computer can pick it up. One session works on a map at a time. List it under "In progress" in `docs/state.md`.

```markdown
# <Effort>

## Destination
<what is true at the end, in a line or two>

## Decided
- **<question>** <answer, and why>

## Open
- **<question>** Settle by: talk | look up | try | ask someone | chore. Waits on: <question, or nothing>

## Not clear yet
- <something you can tell is coming but can't ask sharply>

## Out of scope
- <what, and why>

## Pieces
1. <what it delivers>. Waits on: <piece, or nothing>
```

## Draw it

1. **Destination first.** Talk it through as in `shape` until the user agrees on it. It decides what is in scope.
2. **Go wide before deep.** Walk the whole space and collect the open decisions. If there are only a few and you can settle them now, you don't need a map: go back to `shape`.
3. **Sort them.** If you can ask the question precisely, it is Open, even when it has to wait. If you can't, it goes under "Not clear yet". Leave it vague there instead of guessing at its parts.
4. **Start the look-ups** and show the user the map, with the questions that can be settled now.

## Settle by

- **Talk:** a round of questions, as in `shape`. Only the user can answer these. Never answer for them.
- **Look up:** facts from docs, an API or the code. Do these without the user, in subagents side by side, and save a long result beside the map with its sources.
- **Try:** a throwaway mockup or prototype, as in `shape`. The user's reaction is the answer.
- **Ask someone else:** a client or colleague has the answer. Write them one short page of questions, most important first, saying what the answers decide. The user sends it.
- **Chore:** something that has to happen first, such as an account, access or sample data. Do it if you can, otherwise give the user exact steps.

These say what to do next. They aren't ticket types, and nothing gets filed in a tracker unless the user asks.

## Work it

Open the map, say in two lines what is decided and what is next, and take the question that unblocks the most. Group questions that belong together into one round. Refer to questions by name, not number.

After each answer, update the file: move it to Decided, sharpen anything in "Not clear yet" that can now be asked, and change or drop questions the answer overtakes. Work past the destination goes to "Out of scope" with the reason.

Go on while the conversation is still useful. When it gets long or the user has had enough, commit the map and stop there.

## Finish

When Open and "Not clear yet" are both empty, write the Pieces in build order, each small enough for one spec. Then continue with `shape` for the first piece's spec, without waiting to be told. A piece whose decisions are all settled can go ahead while the rest of the map is still open.
