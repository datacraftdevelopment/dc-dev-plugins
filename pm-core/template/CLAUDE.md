# <Project>

<One or two sentences: what this is, who it is for, and what is true when it succeeds.>

## Commands

- Test: `<command>`
- Build or run: `<command>`

## How we work

- `docs/state.md` is where things stand. Read it first and keep it current. Specs go in `docs/specs/`, lasting decisions in `docs/adr/`.
- Commit working steps as you go without asking. When I say I'm stepping away or wrapping up, that is my go to commit, push, merge finished work into the main branch once its checks pass, delete the merged branches and worktree folders, and get ready for the next session.
- When I mention an idea for later, save it under Ideas in `docs/state.md` (or in `docs/backlog.md` if there is one) and carry on. Nothing gets built until I pick it.
- Ask first for a production deploy or release, anything a client will see (messages, or posts and status changes in their tracker), deleting data, or merging past a failing check.
- Bring me decisions about scope, taste and anything hard to undo, grouped in one message with a recommendation each. Settle the rest and tell me.
- Think independently. Weigh what other agents say; don't just follow it.

## Checking work

Test what you changed once, run the full suite once at the end, and don't rerun what already passed. For risky changes, check as much as you need. Fix the code, never the test.

## Things you can't see from the code

- <Quirks, rules and constraints that would surprise a newcomer. Delete this section if there are none.>
