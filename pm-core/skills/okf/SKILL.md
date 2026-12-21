---
name: okf
description: OKF (Open Knowledge Format) 0.3 conventions for knowledge/ bundles, covering concept frontmatter, sources, trust, retiring and moving concepts, index.md and log.md. Use when creating or editing files in a knowledge/ folder, writing entity docs (tables, systems, endpoints, processes), deciding whether to start a knowledge bundle, upgrading an older bundle, or when the user mentions OKF, a knowledge bundle or a project knowledge base.
---

# OKF knowledge bundles

The format is [OKF v0.3](https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md): Markdown files with YAML frontmatter, no tools required. This page is the part we use. Open the spec for anything it doesn't cover. The project's CLAUDE.md decides when a bundle starts and what goes in it.

## A concept

One `.md` file about one thing. Only `type` is required. Add another key when a reader would use it.

```markdown
---
type: FileMaker Table
title: Customers
description: One row per client company; hub of the CRM graph.
generated: { by: claude-code/claude-opus-5-6, at: "2026-12-21T18:30:00Z" }
sources:
  - id: ddr
    resource: https://example.com/exports/ddr-2026-12-01.xml
    title: DDR export, 2026-12-01
---

# Schema
| Field | Type | Notes |
|---|---|---|
| id | Text | UUID, set on create[^ddr] |

Joined to [invoices](invoices.md) on `customer_id`.

[^ddr]: DDR export, 2026-12-01
```

- `type` is free text that explains itself: `API Endpoint`, `Playbook`, `Metric`. Accept types you don't know.
- `resource` is the address of the real thing, when there is one.
- `generated` says who last changed the meaning and when. Use `human:<id>` when a person wrote it. Leave it alone for formatting and link fixes.
- `sources` says where the facts came from. Tie a single claim to its source with a footnote named after the source's `id`. Cite raw material, don't copy it in. Other OKF tools won't open a path that leads outside the bundle.
- Quote timestamps, and give times an offset such as `Z`. Keep keys you don't recognise.

## Trust and age

- `verified: { by: "human:<id>", at: "…" }` means that person checked this content. Write it only when they said they did. Your own check against the source is recorded under your own name, in the same form as `generated.by`.
- A check counts only if it is as recent as `generated.at`. After you change a concept a person had verified, it is unverified again. Leave the old entry as history and don't move its date.
- `status: draft` marks unfinished knowledge. No `status` means stable.
- `stale_after` is a real date to check again, such as a contract end or a version's end of life. Leave it out when there isn't one. Past that date, check before relying on the content; it isn't necessarily wrong.

## Retiring and moving

Keep the old file with `status: deprecated` and `superseded_by: /path/to/new.md`, so links still work. When you meet a deprecated concept, follow `superseded_by`.

## The bundle

- The root is the `knowledge/` folder. Start flat, with one file if that is all there is. Add folders when the list outgrows a screen.
- A path starting with `/` resolves from the root, and any other path from the file it is in. Use relative paths for links, because they also work on GitHub, and `/` paths in frontmatter.
- A broken link marks knowledge nobody has written yet. Leave it.
- `index.md` and `log.md` are never concepts. The index is a grouped list of links with one-line descriptions; read it before the files. The root one carries `okf_version: "0.3"` in frontmatter, plus a `description` of what the bundle is for. Keep that frontmatter when you rewrite the list.
- `log.md` is optional: `## YYYY-MM-DD` headings, newest first, one line per meaningful change, no frontmatter.
- If a fact touches several things, put it on the one it is about and link to the others.
- When a quirk note proves lasting, move it into a concept and leave no copy behind.

## Older bundles

Version 0.1 files are still readable, so don't convert a bundle in one sweep unless asked. When you next change a file, turn `timestamp` into `generated.at` and the `# Citations` list into `sources`. If you don't know who wrote the old content, leave `timestamp` until you change the content itself. Set `okf_version` once every file is converted.

## Leave out

- Sessions, task lists and scratch notes. They aren't concepts.
- Checkers, index generators and required fields of our own.
- Attested computations (a number that must come from one approved query, with proof it ran). Read section 10 of the spec if a project needs that.

With no local rule, start a bundle when the same facts about real things keep coming up across sessions, when the catalog is the deliverable, or when something else will read it.
