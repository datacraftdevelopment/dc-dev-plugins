---
name: backlog
description: "Keep the work someone might do apart from the work that was decided: catch ideas as they come, take in a long list from a client or a meeting, sort it, and help the user choose what gets done. Use when the user says \"idea:\", \"add this to the backlog\", \"here's the client's list\", \"go through these requests\", \"what should we do next out of these\" or \"clean up the backlog\", or shares meeting notes, a Granola link or a transcript."
---

# Backlog

A request is not a decision. Everything asked for is logged with an outcome, even "nothing to build". Only what the user picks gets built.

- **`docs/state.md`** holds only the active work: in progress and next.
- **`docs/backlog.md`** is the record of what was asked for and what became of it. A few loose ideas can stay under Ideas in the state file. Make the backlog file when a list arrives or the ideas outgrow the page, move them all into it, and leave a link under Ideas.

Each meeting or list gets its own letter, so "what's left from the last call" has an answer:

```markdown
# Backlog

## Ideas
- <date>: <idea>

## C. <date> <meeting or list>
Their order: C2, C1. Notes: <path or link>

- [ ] **C1. <request in a few words>** (feature, large) "<their words>". To decide.
- [ ] **C2. <request>** (bug, small) "<their words>". Picked <date>. Spec: <path>
- [ ] **C3. <request>** (change, medium) "<their words>". Not now: <why, and what would bring it back>
- [x] **C4. <request>** (change, small) "<their words>". Done <date>, <pull request or commit>
- [x] **C5. <request>** "<their words>". Declined <date>: <why, who decided>

Questions for them:
- [ ] **CQ1.** <question>. Holds up C1.
```

When everything under a letter has a final outcome, move that section to `docs/backlog-done.md`, so this file stays short enough to read. In a public or shared repo, leave out client names and private details.

An older project's `TASKS.md` can stay the backlog as it is. Say so in `CLAUDE.md`, and read it wherever this skill says `docs/backlog.md`.

If the client has a tracker of their own, such as Basecamp, this file stays the one source of truth. Put their item's id on the line instead of copying statuses back and forth, and never edit what they wrote.

## One idea

Save it at once, say so in a few words, and carry on with the work. Don't discuss it unless the user does.

## A meeting in Granola

The user may paste the summary, paste a link, or just say which meeting. With the Granola connector, find it by link, name or date.

1. **Start with the user's own notes,** then the summary. What they typed during the meeting often holds the priority order. The screenshots show what was on screen when something was discussed.
2. **Then read the transcript** for what the client asked for, complained about, decided and said about timing. A summary drops small requests and can turn one into something else. Read it whole when you can: search excerpts are cut short. If you can't reach it, say the list comes from the summary alone.
3. **Tell apart** what the client asked for, what the user promised, and what was only talked about. A suggestion from the user isn't a client request. Transcripts often don't name the speaker, so say when you aren't sure who said it.
4. **Keep a short note** in `docs/meetings/YYYY-MM-DD-<topic>.md`: the client's order, what was decided, useful background, anything unclear, and the Granola link. Leave the transcript in Granola.

Then treat the requests as a list, below. What the user wants back is a plan to agree on, not another summary.

## A list from a client or a meeting

1. **Take in everything.** One line per request with their own words, and the order they asked for on top. Split a line that holds two requests. If one repeats an earlier item, link the two.
2. **Look before asking.** Read the code to tell a bug from a change, see what already exists and judge the size. Reproduce a bug if that is quick. Size is a rough guess for choosing, not a quote.
3. **Recommend.** Show the list in groups: do now, not now, decline, and needs an answer from the client. Give each line a short reason. Follow the client's order unless you say why not, and name requests that conflict or belong together.
4. **The user decides,** in one round: "yes to all", "yes, but not C3". Mark each line, and put the picks under Next in `docs/state.md` by their number, in order.
5. **Draft what goes to the client:** what is planned, what isn't, and all the questions together. Nothing reaches a client, by message or in their tracker, until the user approves that exact text. Picking the work or stepping away is not that approval.

## Then build what was picked

- **A bug:** `lead`. Start from one command or set of steps that shows it failing.
- **A small, clear change:** just do it, then `land`.
- **A feature in something that already exists:** `shape`. Read how the product works now and match its design and its words. The spec also says what must keep working.
- **Something new from scratch:** `shape`, or `map` when it is big or foggy. Show a mockup or prototype early.

Several small picks can share one spec and one branch when they touch the same part. When a pick is merged and works, mark it done. If people will see the change, keep a before and after screenshot for the client.

## Clean up

When asked, or when the list is too long to read, link repeats, mark finished work and ask about the oldest items in one round. Nothing is deleted, and nothing is declined without the user.
