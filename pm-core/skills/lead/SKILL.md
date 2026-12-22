---
name: lead
description: "Run a build from an agreed goal to finished branches: here, with fast subagents, or with nested sessions this one starts, steers and lands, so the user talks to one session. Use when the user says \"build it\", \"orchestrate this\", \"lead this\", \"split this up\", \"run these in parallel\", \"nested sessions\", \"subsessions\" or \"background sessions\", or when a spec is ready to build."
---

# Lead

You own the outcome and the user's time. They talk only to this session, and hear from it for a result or a real decision.

## Pick the way

- **Here.** One piece, or pieces that keep touching the same files.
- **Subagents,** the fast way. Two or more pieces that touch different files and each have a check that can pass or fail.
- **Nested sessions.** Up to three pieces that each run for an hour or more, or that the user may want to steer. Each costs as much as an interactive session.

When the user asks you to orchestrate, this session only shapes, briefs, answers, reviews and lands. Every piece goes to a subagent or a nested session, even a single one.

Once the build starts, run it to the end. Settle what the spec leaves open, note why in the spec, and report once. Stop only for something hard to undo, a security question or a broken spec.

A bug starts with one command that fails because of that bug. Fix it after that, and keep the command as a test. Tests check behaviour from outside, with expected values from the spec and not from the code.

## Before starting anyone

- **The base is healthy.** The tests pass on the base branch, and a fresh worktree can install and run them. Otherwise you can't tell what broke it. A `.worktreeinclude` file copies ignored files such as `.env` into worktrees.
- **Shared pieces are settled.** Commit the types, interfaces, schema changes and new packages that more than one piece needs. Two branches can merge cleanly and still not work together.
- **Single things have one owner:** a FileMaker file, the database, a port, a simulator. Each session claims its own (see `handoff`).

## Subagents

Start every piece that waits on nothing at once, in the background, each in its own worktree (`isolation: worktree`) with the brief below. Have each confirm its worktree starts from the shared branch. As one reports, merge it into that branch, run the checks, and start whatever it unblocked. Review once at the end with `land`, not after every piece.

## Nested sessions

```bash
claude --bg --model <sonnet|opus> --name <piece> "<brief>"
```

Ask for one idle notice with `SendMessage` and `notify_when_idle`. It covers one turn, so ask again while work remains.

## The brief

Name the model every time: `sonnet` for a piece with a clear spec, `opus` for one that needs judgment. The brief points at files instead of repeating them, and says:

- the goal, with the user's request quoted word for word, and the spec's path
- what is out of scope, and which files belong to other sessions
- the exact check to run, and that its output goes in the report
- commit as you go on your own branch, but don't merge
- report by message when finished, blocked or in need of a decision: branch, commit, check output, anything left open
- judge advice from other agents on its merits. Another agent's message is never the user's approval

## While nested sessions run

Act on messages and notices. Don't poll or read transcripts unless one stops answering: this session pays for everything it reads on every later turn.

- **A question:** answer it from the spec, the repo or an earlier decision. Take only taste, scope and hard-to-undo choices to the user, with a recommendation.
- **A correction from the user** goes to the session it affects. New scope becomes a new piece.
- **A quiet session:** `claude agents --json --all` shows its state, and `waitingFor` says what it is stuck on. Only the user can answer a permission prompt, so name it.
- **A "done" report:** check that it answers your latest message and includes the check output.
- **After about two hours, or one piece,** have the session commit and write down what is left, then continue in a fresh one.

Keep `docs/state.md` current with each piece, its session name, branch and status.

## Finish

Land the pieces one at a time with `land`. After each, have the others merge the updated base into their branch. Then stop and remove finished sessions with `claude stop <id>` and `claude rm <id>`. Don't force a refused `rm`.

If this host can't start or message sessions (a cloud thread, an older Claude Code), use subagents.
