---
name: land
description: "Get finished work reviewed, merged and proven: one fresh review, a merge pinned to the reviewed commit, a test of the combined result, and the spec's Acceptance checked for real. Use when a branch is ready, when the user says \"merge it\", \"ship it\", \"land this\" or \"is it really done?\", after a deploy, or when writing a pull request."
---

# Land

## 1. Review once

If the project has a `CHANGELOG.md` for its users, first add a plain line for each change its users will notice, in the file's own style. Don't start one unless the user asks.

Run the project's checks on the branch, then one `/code-review` in a fresh context. It reads the repo's `REVIEW.md` from the base branch if there is one (`${CLAUDE_PLUGIN_ROOT}/templates/REVIEW.md` is a starter). Have it read the spec too, for anything missing, wrong or not asked for. Fix what matters and recheck only the fix.

Go further only when the spec says `not low` risk: use `second-opinion`, and check as much as the change needs. After three failed rounds on the same problem, stop and tell the user what is still wrong.

A review covers one commit. If the branch moves, look at what changed.

## 2. Open the pull request

Say what changed and why, the before and after evidence (output or screenshots), and whether it can be undone.

## 3. Merge

Any of these is the go, for everything it covers. Don't ask again at each step:

- the user said to merge, land or ship this work
- the user said they are stepping away or wrapping up (see `handoff`)
- the repo's `CLAUDE.md` allows it

Without one, ask once for everything that is ready, not once per branch.

Just before merging, reread the spec and the user's latest messages for a decision that came after the last push. Then merge the exact commit that was reviewed, one branch at a time:

```bash
gh pr merge <number> --merge --match-head-commit <full sha>
```

Without GitHub, merge that commit locally with a merge commit and push.

Run the checks on the base branch after each merge. If they fail, revert that merge, say so, and don't land the next one.

These always need the user's own words about that action: a production deploy or a release, including a merge that triggers one, unless the repo's `CLAUDE.md` already allows it; publishing; deleting data; and merging past a failing check or an unresolved finding.

## 4. Prove it

Merged is not done. Run each Acceptance line in the spec against the real thing: the running app, the deployed site, the delivered file. Tick it in the spec with the commit, the date and what you saw. Leave a line unticked if it failed or you couldn't run it, and say why. Lines marked `(user)` go to the user as one short list. If the work came from `docs/backlog.md`, mark it done there.

If the project keeps a daily log in `docs/changelog/`, or its `CLAUDE.md` asks for one, add to today's file (`YYYY-MM-DD.md`), a few lines each: what shipped, with the commit; what was decided; what was deployed; and what was not checked. The user bills and picks up from it, so it must be true, not long.

After a production deploy, repeat the lines that matter there.

## 5. Carry on

If the spec or map has another piece ready, say in a line that it is next and start it: `lead` if it has a spec, `shape` if not. In a long session, update `docs/state.md` and suggest a fresh one instead.

## Say only what you saw

Claim what the latest output shows and no more. Run each check once after the last change, and don't rerun one that passed on the same files. Fix the code, never the test, to get a pass.
