---
name: shape
description: "Work out what to build before building it: the goal, a mockup when there are screens, what done looks like, and what is out of scope. Use when the user has an idea, a vague request or a problem to think through, says \"let's figure out\", \"grill me\", \"spec this\" or \"mock it up\", or when starting work whose outcome isn't clear. A small, clear request skips this and just gets done."
---

# Shape

The user's judgment matters most here, so spend their time here and not later. The result is a short spec that a session with none of this conversation could build from.

## Talk it through

Read the repo, `docs/state.md` and any related spec first, so you never ask what a file can answer. Then have a conversation. Say what you think, push back on a weak premise, and offer a better framing when you see one.

Ask one question at a time, each with your recommendation. Ask only where the answer changes the outcome: what it does for whom, what is out of scope, what would be hard to undo, what the user will see. Settle technical choices yourself and list them, so the user can overrule one.

## Show screens early

For anything with a screen, take a small sample of real-looking data, build a throwaway mockup on it, and get the user's yes before writing the spec. Good logic behind a screen the user didn't want is wasted work. A mockup is one HTML file kept out of the product code. For a full design pass, use `design-handoff`.

## Write the spec

Save it as `docs/specs/YYYY-MM-DD-<topic>.md`, a page or less, and commit it:

- **Goal.** Quote the user's request word for word, then the outcome in a sentence or two.
- **What it does,** from the user's side.
- **Out of scope.**
- **Decisions,** one line each with the reason. Link the approved mockup.
- **Risk.** `low`, or `not low` for auth, payments, data, migrations, CI, secrets, or anything hard to undo.
- **Acceptance.** Under `## Acceptance`, three to six lines like `- [ ] A1: <what you can observe>. Verify: <command, URL or what to look at>.` Mark a line `(user)` when only a person can judge it.

If you can't write an Acceptance line, the goal isn't clear yet. Go back to the conversation.

When the user agrees with the shape, that is the go to build unless they say otherwise. Continue with `lead`.

## Too big or too foggy for one spec

List the open decisions in `docs/maps/<effort>/map.md`, with what each one waits on. Settle one or two a session, starting with those that block the most, and write each answer there with its reason. When none are left, the map ends in a list of pieces in order, and each piece gets its own spec.

## Runway

Only if `runway repo which` prints this repo's name, and the work is several independent pieces that a check can judge: ask once whether to run it through the Runway app or build it here. Yes goes to `agent-runway:file-tickets`. Otherwise don't mention Runway.
