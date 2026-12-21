# pm-core

The small pm, written for Opus 5.6 and Fable 5.2. It says what done looks like and leaves the how to the model. Rules that must hold are enforced by checks, not by louder text.

**Status: 0.1.0, not yet proven on real work.** `pm` and `pm-sp` are unchanged. Install one of the three on a machine, never two: they share the credential guard and several skill names.

```
/plugin uninstall pm-sp@dc-dev-plugins
/plugin install pm-core@dc-dev-plugins
```

## The core

| Skill | What it does | Say |
|---|---|---|
| `shape` | Goal, mockup for anything with a screen, a one-page spec with Acceptance lines | "let's figure out…", "grill me", "spec this" |
| `lead` | Builds here by default, or runs up to three nested sessions and lands their work | "build it", "nested sessions" |
| `land` | One fresh review, a merge pinned to the reviewed commit, then proof on the real thing | "merge it", "is it really done?" |
| `handoff` | Opens, re-aims and closes a session from `docs/state.md` | "what's next", "stepping away" |

Extras load only when a job needs them: `second-opinion`, `design-handoff`, `domain-modeling`, `okf`, `ui-test`, `gate-hooks`, `credential-guard`, `scaffold`.

## Stepping away

One phrase commits, pushes, merges what is finished, removes merged worktree folders and branches, updates the state file and reports. It never merges unfinished work or past a failing check, and it leaves production deploys and releases to you.

`scripts/cleanup.py` does the deleting. It removes a branch only when all its commits are in the base, and a folder only when it is clean and holds no ignored file that exists nowhere else. It never forces.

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

## What it assumes

- `git`, `gh` and Python 3.9 or later.
- Claude Code 2.1.236 or later for nested sessions, 2.1.333 or later for `/code-review` to read `REVIEW.md`.
- Ringer on the Mac for `ui-test` and for the second vendor in `second-opinion`. See the marketplace README.
- `agent-runway` only in repos that use the Runway app. Specs use the same `## Acceptance` lines, so `file-tickets` can read them. Its shaping and building skills overlap with these, so leave it off elsewhere.
- Not upstream Superpowers. It tells every session to load a skill before doing anything, which works against this plugin.

## What was left out

| From pm or pm-sp | Now |
|---|---|
| `whats-next`, `checkpoint`, `stepping-away`, `session-succession` | `handoff` |
| `discovery`, `fast-grill`, and agent-runway's shaping skills | `shape` |
| `nested-sessions`, `orchestrate`, and agent-runway's plan-running skills | `lead` |
| `ship-acceptance`, `pr`, `verify-before-done`, `review-policy` | `land`, with `templates/REVIEW.md` |
| `codebase-design`, `research`, test-first and debugging skills | Dropped on the guess that these models do it unprompted. Restore one if results get worse |
| `granola-transcript` | Dropped: the Granola connector now takes the shared links it worked around |
| `board`, pm's `runway` | Dropped |

## Adding to it

Add a rule only when a real run went wrong without it, and cut any rule that makes no difference. Keep each core skill under about 750 words; `tests/test_pm_core_plugin.py` checks.
