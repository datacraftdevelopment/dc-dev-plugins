---
name: second-opinion
description: "Have fresh readers, one from another vendor when there is one, check a big spec or a risky branch before it goes ahead. Use when a wrong decision would be expensive, or when the user says \"second opinion\", \"get Sol on this\" or \"cross-review\"."
---

# Second opinion

For expensive mistakes only: a project-sized spec before it is built, or a branch whose spec says the risk is not low. Everything else gets the single review in `land`.

Give each reader the same packet at the same time. None sees another's answer or this conversation.

- **Opus,** as a fresh subagent with `model: opus`. This one is always available.
- **Sol,** from another vendor, if Ringer is installed (engine `codex`; the `ringer` skill has the details). Never call Codex directly. Without Ringer, skip it and don't ask for it.

**For a spec,** send its path and the repo, and ask: what would you still need to know to build this, which decisions are hard to undo, and which Acceptance lines couldn't you prove?

**For a branch,** send the base and head commits, the spec, `REVIEW.md` and the test output, and ask for findings with a severity, a file and line, and the rule or Acceptance line each one breaks. Ask them to look for a lowered bar too: skipped tests, loosened thresholds, stubs.

Merge the answers and judge each point on its merits. Agreement between readers is not proof, and one reader alone can be right. Fix what holds up, recheck only the fix, and take hard-to-undo choices to the user.

If a reader fails, retry once and go on with the other. Say who read it.
