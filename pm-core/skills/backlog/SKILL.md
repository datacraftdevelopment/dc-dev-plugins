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

The user usually pastes only the summary. That says which meeting it was. It isn't enough to plan from, because nuance gets lost in it. Pull the full transcript every time, without being asked.

1. **Find the meeting** with the Granola connector: by link, or by matching the pasted title, headings, people and date. Check that the headings match. If two meetings fit, ask which one.
2. **Read the user's own notes, then the whole transcript,** page after page to the end. Search excerpts are cut short and don't count as reading it. The typed notes often hold the priority order, and the screenshots show what was on screen. Listen for what a summary flattens: the reason behind a request, conditions, doubts, a change of mind, dates, small asks said in passing.
3. **Tell apart** what the client asked for, what the user promised, and what was only talked about. A suggestion from the user isn't a client request. The microphone is usually the user and system audio the others, but not always, so say when you aren't sure who said it.
4. **Keep a short note** in `docs/meetings/YYYY-MM-DD-<topic>.md`: the client's order, what was decided, useful background, anything unclear, and the Granola link. Leave the transcript in Granola, and leave personal talk (health, family, money) out of every project file.

If the transcript can't be reached, stop before planning, say why, and ask the user to connect Granola or paste it. Go on from the summary alone only if they say so.

Then treat the requests as a list, below, and say first what the transcript added or changed compared with the summary. What the user wants back is a plan to agree on, not another summary.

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
