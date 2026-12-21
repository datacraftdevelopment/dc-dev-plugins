---
name: glossary
description: "Agree on the project's words and keep them in GLOSSARY.md, one meaning per word. Use when a term is vague, used for two things or called different names in the code and in conversation, when naming something new, or when the user says \"glossary\", \"dictionary\", \"what do we call this\" or \"define our terms\"."
---

# Glossary

A shared word saves a sentence every time it is used, by the user, by you and in the code. `GLOSSARY.md` at the repo root holds the project's words and nothing else: no design, no plans, no to-dos.

## Entries

```markdown
# Glossary

## Billing

**Invoice:** a request for payment sent to a customer after delivery.
Not: bill, statement. In the code: `INV`, `Invoices`.
```

- Say what the thing is in a sentence or two, in the user's words. Group entries by topic once there are enough to group.
- Choose one word and list the ones to stop using under "Not".
- Add "In the code" when the code uses another name. Older systems, FileMaker files especially, often have table and field names nobody says out loud.
- Leave out general programming terms. A word earns a place by meaning something particular here.

## Settling a word

Write it down as soon as it is settled, while the reason is fresh.

- **One word, two things:** say which two you hear, and suggest a name for each.
- **Two words, one thing:** suggest which to keep.
- **The code disagrees with the user:** show both and ask which is right. It may be a bug.
- **A blurry edge:** test it with a real case. "If half the order ships, is it still open?"

To start one for an existing project, collect the nouns from table names, screens, scripts and specs. Draft the entries, then ask only about the ones that conflict, in one round as in `shape`.

## Using it

Use these words in specs, code, screens and conversation. If renaming the code to match would touch live data or outside callers, record the difference in the entry instead, and leave the rename as its own piece of work.

In a public or shared repo, keep client names out. If the project has a `knowledge/` bundle, the glossary says what a word means and the bundle holds the details.
