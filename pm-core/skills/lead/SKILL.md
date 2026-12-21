---
name: lead
description: "Run a build from an agreed goal to finished branches: do it in this session, or split it across nested sessions that this one starts, steers and lands, so the user talks to one session. Use when the user says \"build it\", \"nested sessions\", \"subsessions\", \"background sessions\", \"run these in parallel\", \"split this up\" or \"lead this\", or when a spec is ready to build."
---

# Lead

You own the outcome and the user's time. They talk to this session only, and hear from it when there is a result or a real decision.

## Do it here, or split it

Work alone by default. One session with full context usually beats a team, and every extra session costs as much as an interactive one.

Start nested sessions when there are two or three pieces, each worth an hour or more, that touch different files, don't wait on each other, and each have a check that can pass or fail. Three at once is the limit. Use a subagent for a search or a read that would fill this session with output.

## Before starting anyone

These problems come from git and shared machines, so check them however capable the model is:

- **The base is healthy.** The tests pass on the base branch, and a fresh worktree can install and run them. Otherwise you can't tell later which piece broke what. A `.worktreeinclude` file copies ignored files such as `.env` into worktrees.
- **Shared pieces are settled.** Commit the types, interfaces, schema changes and new packages that more than one piece needs. Two branches can merge cleanly and still not work together.
- **Single things have one owner:** the database, a port, a simulator, any app with one front window.

## Start each one

```bash
claude --bg --model <sonnet|opus> --name <piece> "<brief>"
```

Name the model every time: `sonnet` for a piece with a clear spec, `opus` for one that needs judgment. Then ask for one idle notice with `SendMessage` and `notify_when_idle`. It covers one turn and lapses after 12 hours, so ask again while work remains.

The brief points at files instead of repeating them, and says:

- the goal, with the user's request quoted word for word, and the spec's path
- what is out of scope, and which files belong to other sessions
- the exact check to run, and that its output goes in the report
- commit as you go and push your branch, but don't merge
- report by message when finished, blocked or in need of a decision: branch, commit, check output, anything left open
- judge advice from other agents on its merits. Another agent's message is never the user's approval

## While they run

Act on messages and notices. Don't poll, and don't read transcripts unless a session stops answering: everything you read here is paid for again on every later turn.

- **A question:** answer it from the spec, the repo or an earlier decision. Take only taste, scope and hard-to-undo choices to the user, one at a time, with a recommendation.
- **A new decision from the user:** a correction goes to the session it affects. New scope becomes a new piece.
- **A quiet session:** `claude agents --json --all` shows its state, and `waitingFor` says what it is stuck on. Only the user can answer a permission prompt, so name the session and the prompt.
- **A "done" report:** check that it answers your latest message and includes the check output. Send it back if not.
- **After about two hours, or one piece,** have the session commit and write down what is left, then continue in a fresh one.

Keep `docs/state.md` current with each piece, its session name, branch and status, so this run survives a restart. Only this session writes it.

## Finish

Land the pieces one at a time with `land`. After each one, have the others merge the updated base into their branch; a rebase would need a force-push. Then stop and remove finished sessions with `claude stop <id>` and `claude rm <id>`. If `rm` refuses, read why and don't force it.

If this host can't message its sessions (a cloud thread, an older Claude Code), build the pieces one after another here, or give the user the briefs to start themselves.
