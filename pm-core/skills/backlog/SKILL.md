---
name: backlog
description: "Keep the work someone might do apart from the work that was decided: catch ideas as they come, take in a long list from a client or a meeting, sort it, and help the user choose what gets done. Use when the user says \"idea:\", \"add this to the backlog\", \"here's the client's list\", \"go through these requests\", \"what should we do next out of these\" or \"clean up the backlog\", or shares meeting notes full of requests."
---

# Backlog

A request is not a decision. Everything asked for is logged and stays logged, whatever happens to it. Only what the user picks gets built.

- **`docs/state.md`** holds only the work that is active: in progress and next.
- **`docs/backlog.md`** is the full record of what was asked for and what became of it. A few loose ideas can stay under Ideas in the state file. Make the backlog file when a list arrives or the ideas outgrow the page, move them all into it, and leave a link under Ideas.

```markdown
# Backlog

## To decide
- **<what they want, in a few words>** (bug | change | feature) <the problem behind it>. From: <who or which meeting>, <date>. Size: <small | medium | large | unknown>

## Picked
- **<item>** <date>. Spec: <path, if it has one>

## Not now
- **<item>** <why, and what would bring it back>

## Declined
- **<item>** <why, who decided>, <date>

## Done
- **<item>** <date>, <pull request or commit>. From: <who>
```

In a public or shared repo, leave out client names and private details.

## One idea

Save it at once, say so in a few words, and carry on with the work. Don't discuss it unless the user does.

## A list from a client or a meeting

1. **Take in everything.** One line per request, in the client's meaning, with its source. Split a line that holds two requests, and merge repeats, including ones already in the backlog, planned, built or declined.
2. **Look before asking.** Read the code to tell a bug from a change, see what already exists and judge the size. Reproduce a bug if that is quick. Size is a rough guess for choosing, not a quote.
3. **Recommend.** Show the list in groups: do now, not now, decline, and needs an answer from the client. Give each line a short reason. Put broken things and quick wins first, and name requests that conflict or belong together.
4. **The user decides,** in one round: "yes to all", "yes, but not the export". What they pick moves to Picked and goes to Next in `docs/state.md`, in order. The rest goes under Not now or Declined with the reason, so it isn't argued again next month.
5. **Offer a short reply to the client** with what is planned, what isn't and what you need from them. The user sends it.

## Then build what was picked

- **A bug:** `lead`. Start from one command or set of steps that shows it failing.
- **A small, clear change:** just do it, then `land`.
- **A feature in something that already exists:** `shape`. Read how the product works now and match its design and its words. The spec also says what must keep working.
- **Something new from scratch:** `shape`, or `map` when it is big or foggy. Show a mockup or prototype early.

When a pick is merged and works, move it to Done. Several small picks can share one spec and one branch when they touch the same part.

## Clean up

When asked, or when the list is too long to read, merge repeats, move finished work to Done and ask about the oldest items in one round. Nothing is deleted, and nothing is declined without the user. If Done gets long, move it to `docs/backlog-done.md`.
