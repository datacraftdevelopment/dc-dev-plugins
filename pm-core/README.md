# pm-core

The small pm, written for Opus 5.6 and Fable 5.2. It says what done looks like and leaves the how to the model. Rules that must hold are enforced by checks, not by louder text. It runs on its own: no other plugin is needed.

**Status: 0.1.4, not yet proven on real work.** `pm` and `pm-sp` are unchanged. Install one of the three on a machine, never two: they share the credential guard and several skill names.

```
/plugin uninstall pm-sp@dc-dev-plugins
/plugin install pm-core@dc-dev-plugins
```

## The core

| Skill | What it does | Say |
|---|---|---|
| `shape` | The conversation, a mockup or prototype when trying it beats talking, a one-page spec with Acceptance lines | "let's figure out…", "grill me", "spec this" |
| `map` | For big, foggy work: the destination, the decisions still open and what isn't clear yet, settled across sessions | "map this", "wayfinder", "work the map" |
| `lead` | Builds here, with parallel subagents, or with up to three nested sessions, then lands the work | "build it", "orchestrate this", "nested sessions" |
| `land` | One fresh review, a merge pinned to the reviewed commit, then proof on the real thing | "merge it", "is it really done?" |
| `handoff` | Opens, re-aims and closes a session from `docs/state.md` | "what's next", "stepping away" |

Extras load only when a job needs them: `backlog`, `second-opinion`, `design-handoff`, `glossary`, `organize`, `okf`, `ui-test`, `gate-hooks`, `credential-guard`, `scaffold`.

## Two kinds of work

- **New, from scratch:** `shape` (or `map` when it is big), then build.
- **Changes to something that exists:** bugs, features and client requests go through `backlog`. It takes in a long list or a Granola meeting, sorts it and recommends. You pick, and only what you pick moves to Next in `docs/state.md`. `docs/backlog.md` keeps every request under the meeting it came from, with what became of it: picked, not now, declined or done. Then a bug or small change is just done, and a feature goes through `shape`.

## Stepping away

One phrase commits, pushes, merges what is finished, removes merged worktree folders and branches, updates the state file and reports. It never merges unfinished work or past a failing check, and it leaves production deploys and releases to you.

`scripts/in_use.py` keeps two sessions from changing the same FileMaker file or live database at once. A session claims it first, and a second one is told who has it. Every worktree sees the claims. Another computer doesn't.

`scripts/cleanup.py` does the deleting. It removes a branch only when all its commits are in the base, and a folder only when it is clean, nothing is running in it, and it holds no ignored file that exists nowhere else. It never forces.

**Auto mode blocks merging a pull request no person has approved**, so without this step it may stop at the merge. Allow it once per machine in `~/.claude/settings.json`, keeping any entries you already have:

```json
{
  "autoMode": {
    "allow": [
      "$defaults",
      "Merging this session's own pull requests into the default branch of a repository I own, after its checks pass, when I have said I'm stepping away or wrapping up"
    ]
  }
}
```

## The flow

Talk it through, try anything that is easier to see than describe, write one page, build, land. Small clear requests skip straight to building. Each skill hands over to the next, so you don't need to name them. You are asked for your answers while shaping, a yes on the spec, and a go to merge. There are no tickets: pieces are a list in the spec, and progress is in `docs/state.md`. There are no session logs either: git and the specs hold the history, including what was tried and didn't work. `land` keeps two logs current where a project has them: `CHANGELOG.md` for its users, and `docs/changelog/` with a short file per working day, for billing and picking up cold. Work too big or foggy for one spec gets a `map` first.

## What it assumes

- `git`, `gh` and Python 3.9 or later.
- Claude Code 2.1.236 or later for nested sessions, 2.1.333 or later for `/code-review` to read `REVIEW.md`.
- The Granola connector is optional. With it, `backlog` reads a meeting's summary and transcript itself.
- Ringer is optional. With it, `second-opinion` adds a reader from another vendor and `ui-test` can use Codex to drive the app.
- Turn off `agent-runway`: its shaping and building skills overlap with these.
- Turn off upstream Superpowers. It tells every session to load a skill before doing anything, which works against this plugin.

## What was left out

| From pm or pm-sp | Now |
|---|---|
| `whats-next`, `checkpoint`, `stepping-away`, `session-succession` | `handoff` |
| `discovery`, `fast-grill`, and agent-runway's shaping skills | `shape`. Few questions, grouped in one plain message with a recommendation on each. Technical choices are researched, made for you and listed. The second model on every round is gone; `second-opinion` covers the big ones |
| `nested-sessions`, `orchestrate`, and agent-runway's plan-running skills | `lead` |
| `ship-acceptance`, `pr`, `verify-before-done`, `review-policy` | `land`, with `templates/REVIEW.md` |
| `research`, test-first and debugging skills | A line or two in `lead` and `map`; the rest dropped on the guess that these models do it unprompted. Restore one if results get worse |
| `okf` for format 0.1 | `okf`, rewritten for 0.3 |
| Matt Pocock's `domain-modeling` | `glossary`, our own. Lasting decisions go in `docs/adr/` |
| His `improve-codebase-architecture` and `codebase-design` | `organize`, our own, with a part on FileMaker script folders |
| His `wayfinder` and `grilling` | `map` and `shape`, written fresh with the ideas credited to him: the destination, the fog, questions in rounds. One file instead of tracker tickets, and his four ticket types are now a word saying how to settle each question |
| His `to-spec`, `to-tickets`, `implement`, `implement-spec` | The spec with its pieces, then `lead` |
| Superpowers' brainstorm, plan and subagent run | `shape` then `lead`. Independent pieces run side by side, with one review at the end instead of one per task |
| `granola-transcript` | Dropped: the Granola connector now takes the shared links it worked around |
| `board`, Runway | Dropped |

## Adding to it

Add a rule only when a real run went wrong without it, and cut any rule that makes no difference. Keep each core skill under 800 words; `tests/test_pm_core_plugin.py` checks.
