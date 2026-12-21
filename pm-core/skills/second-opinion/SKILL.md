---
name: second-opinion
description: "Have two fresh readers, one from another vendor, check a big spec or a risky branch before it goes ahead. Use when a wrong decision would be expensive, or when the user says \"second opinion\", \"get Sol on this\" or \"cross-review\"."
---

# Second opinion

For expensive mistakes only: a project-sized spec before it is built, or a branch whose spec says the risk is not low. Everything else gets the single review in `land`.

Send both readers the same packet at the same time. Neither sees the other's answer or this conversation.

- **Sol,** the other vendor, through Ringer on the Mac (engine `codex`; the `ringer` skill has the details). Never call Codex directly. From a cloud session, use Remote Control to the Mac if it is connected.
- **Opus,** as a fresh subagent with `model: opus`.

**For a spec,** send its path and the repo, and ask: what would you still need to know to build this, which decisions are hard to undo, and which Acceptance lines couldn't you prove?

**For a branch,** send the base and head commits, the spec, `REVIEW.md` and the test output, and ask for findings with a severity, a file and line, and the rule or Acceptance line each one breaks. Ask them to look for a lowered bar too: skipped tests, loosened thresholds, stubs.

Merge the answers and judge each point on its merits. Agreement between readers is not proof, and one reader alone can be right. Fix what holds up, recheck only the fix, and take hard-to-undo choices to the user.

If one reader can't run, retry once, go on with the other, and say that only one read it.
