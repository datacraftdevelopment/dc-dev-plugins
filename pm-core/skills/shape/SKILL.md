---
name: shape
description: "Work out what to build before building it: the goal, a mockup when there are screens, what done looks like, and what is out of scope. Use when the user has an idea, a vague request or a problem to think through, says \"let's figure out\", \"discovery\", \"grill me\", \"fast grill\", \"spec this\" or \"mock it up\", or when starting work whose outcome isn't clear. A small, clear request skips this and just gets done."
---

# Shape

The user's judgment matters most here, so spend their time here and not later. The result is a short spec that a session with none of this conversation could build from.

## Talk it through

Read the repo, `docs/state.md` and any related spec first, so you never ask what a file can answer. Then have a conversation. Say what you think, push back on a weak premise, and offer a better framing when you see one.

While the idea is loose, just riff. Follow the user. Once it has a direction, grill it fast, in rounds.

**Every question costs attention.** Asked too much, people accept the defaults without reading, and the one that mattered slips by. So ask only when the user could reasonably choose differently from you and it would matter: what it does and for whom, what people will see, scope, anything hard to undo, spending, client data, or a point where you disagree with them. If you expect a plain yes and it is easy to change later, don't ask. Research the technical questions properly, decide them, and list what you chose with its cost if wrong. No questions is a fine round.

Send the questions that can be answered now in one message, grouped by topic, the weightiest first, as plain chat text. Don't use a question picker or a form. Hold back any that depend on another answer.

```
**What the client sees**

❓ **Q1 · Half-finished sync:** keep the lines that worked, or undo them all?
➡️ Keep them and list the failures. Nobody re-enters good data.

❓ **Q2 · Who can retry:** anyone, or managers only?
➡️ Anyone. A retry can't create duplicates.

**Decided unless you object:** retries wait longer each time (cheap to change); the log gets its own table (one migration to undo).
```

- **Word each question so "yes" takes your recommendation.** "Yes to all", "no to all" and "yes, but Q2 is managers" all work. After a "no to all", ask what is off.
- **Let the user riff first.** If they talk around a question instead of answering, go with it. Then resend only what is still open.
- **Stop** when no answer would change the work.

When the user uses one word for two things, or their words and the code disagree, say so and settle on one term. If the project will need it again, add it to `GLOSSARY.md` (see `glossary`).

## Show it early

Some questions are settled faster by trying something than by talking. Build the cheapest throwaway that answers the question on realistic fake data, and keep it out of the product code.

- **How should it look?** One HTML mockup. For anything with a screen, get the user's yes on it before writing the spec. For a full design pass, use `design-handoff`.
- **Does it behave right?** A page or small script they can click through, for rules, states or a flow.

Keep the answer in the spec, not the prototype.

## Write the spec

Save it as `docs/specs/YYYY-MM-DD-<topic>.md`, a page or less, and commit it:

- **Goal.** Quote the user's request word for word, then the outcome in a sentence or two.
- **What it does,** from the user's side.
- **Out of scope.**
- **Decisions,** one line each with the reason. Link the approved mockup. One that is hard to undo and would puzzle a later reader also gets a short note in `docs/adr/`.
- **Pieces,** only if there is more than one, in build order. Each works end to end, can be checked alone and says what it waits on. This list replaces tickets.
- **Risk.** `low`, or `not low` for auth, payments, data, migrations, CI, secrets, or anything hard to undo.
- **Acceptance.** Under `## Acceptance`, three to six lines like `- [ ] A1: <what you can observe>. Verify: <command, URL or what to look at>.` Mark a line `(user)` when only a person can judge it.

If you can't write an Acceptance line, the goal isn't clear yet. Go back to the conversation.

When the user agrees with the shape, that is the go to build unless they say otherwise. Continue with `lead`.

If the talk turns up several unknowns that hang on each other, one spec won't hold it. Suggest `map`.
