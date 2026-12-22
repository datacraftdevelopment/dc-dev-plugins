---
name: organize
description: "Review existing code, or a FileMaker file's scripts, and sort it into logical chunks: what belongs together, what is tangled, what to move or merge, and in what order. Use when the user says \"organize this\", \"group these scripts\", \"logical chunks\", \"clean up the structure\" or \"review the architecture\", or when one change keeps touching many places."
---

# Organize

A good chunk does one job the business would recognise, has few ways in, and hides how it works. You can change its inside without checking the rest of the system. The user should be able to guess where something lives from its name.

## Look

Go where the user points. Otherwise start with the parts that change most, since tidying code nobody touches pays nothing back. Use the words in `GLOSSARY.md` if there is one. Then find:

- what changes together and what calls what
- one idea spread over many places, or one place doing several jobs
- pieces that only pass work along. If removing one would lose nothing, merge it
- reaching around: code that uses another chunk's insides instead of its way in
- near-copies, and things nothing seems to call

## Show

Show it before changing anything: one HTML page kept out of the repo, or a short list when there is little to say. It has the chunks, each with a name, its job in one line, its ways in and what it holds. Then the tangles, worst first, each with the change you suggest, what it would save, and how risky it is. Say which one you would do first.

Leave alone what already works and rarely changes. If `docs/adr/` explains why something is the way it is, don't reopen it without new evidence.

Settle the chunk names and any disputed placement with the user in one round, as in `shape`. The groupings are your proposal, but the names are theirs.

## Change

Moving and changing are separate commits. First move things without altering what they do, with the checks passing before and after. Then fix tangles one at a time, each a piece with its own check. A big job goes through `shape` and `lead`.

## FileMaker

Claim the file before changing it (`in_use.py`, see `handoff`).

- Work from an XML export of the file (Save a Copy as XML, or the DDR). Use it to find which scripts, layouts, buttons and triggers call each script.
- Make one script folder per chunk, named for the job: Invoicing, Scheduling, Sync. Avoid folders by kind, such as "Button scripts". Inside each, separate the scripts others may call from the helpers only that chunk uses, with a subfolder or a naming prefix. Keep truly shared helpers in one small Utilities folder.
- Moving a script to another folder doesn't break the scripts and buttons that call it. **Renaming can:** Perform Script by name, the Data API, OData, `fmp://` links and outside tools look scripts up by name. Search for the name first, and check server schedules.
- "Nothing calls it" in the export is not proof. Check those same outside callers and custom menus before suggesting a delete, and let the user decide.
- Folders also group the Scripts menu users see, so check what a move changes there.
- Try it on a copy of the file first. The same chunks can order table occurrence groups, layout folders and custom functions.
