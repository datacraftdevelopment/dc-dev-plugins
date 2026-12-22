---
name: handoff
description: "Open, re-aim or close a work session using one state file, so the next session starts where this one stopped. Use when the user says \"what's next\", \"where did we leave off\", \"catch me up\", \"stepping away\", \"wrapping up\", \"I'm done for the day\", \"start a fresh session\", \"checkpoint\" or \"re-aim\", or starts cold without naming any work."
---

# Handoff

`docs/state.md` holds the present: the goal, work in progress, what waits on the user, what is next, loose ideas. It is committed, so another computer or a cloud thread can read it. Git and the specs hold the history. In a public or shared repo it has no client names or private details.

## Open: "what's next"

Pull if the tree is clean, then read `docs/state.md` and the commits and open pull requests since it was last changed. If it disagrees with git, trust git and correct the file. In an older project without one, build it from `TASKS.md`, `docs/specs/`, `docs/plans/` and the newest `_pm/sessions/`, and leave those as they are.

Tell the user in a few lines where things stand, what waits on them, and the one thing you recommend. If they named the work, just start.

## During

Commit working steps as you go without asking. Update the state file when something changes: a piece finishes, the goal moves, a decision is made. If the goal changed, say what it was, what it is now and why, and fix the spec and any session working from the old one. If something fails in a way worth remembering, add a line to the spec: what was tried and why it didn't work. A session that ends without a goodbye should lose nothing.

Before changing something two sessions can't change at once (a FileMaker file, a live database), claim it, and wait if it is taken:

```bash
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/in_use.py" take "<file>" --by <session name>
```

## Close: "stepping away"

This one command is the user's go to commit, push, merge what is ready, clean up and set up the next session. Do it in one pass without questions, then report.

1. **Sort the work.** Finished means its checks pass on the last commit and nothing about it is unresolved.
2. **Finished work:** commit it, push it and merge it with `land`.
3. **Unfinished work:** commit it to its own branch, push it, and leave it unmerged.
4. **Update `docs/state.md`** on the base branch (or in the last branch you merge, if the base takes only pull requests): what is in progress (branch, last good commit, next step), what waits on the user, what is next, new ideas. Remove what is finished.
5. **Clean up after yourself.** Stop the nested sessions and dev servers you started, free what you claimed (`in_use.py free --all --by <session name>`), and delete your scratch files and any mockup no spec links to. Then remove finished worktree folders and branches, including leftovers from earlier sessions. Run it from the main checkout after a fetch:

   ```bash
   python3 "${CLAUDE_PLUGIN_ROOT}/scripts/cleanup.py" --root <main checkout> --base origin/<base> --mine <branches you merged> --old --remote --apply
   ```

   It removes only what is merged, clean and not in use, and lists what it kept and why. Don't force the rest. If only rebuildable output kept a folder, delete it and rerun. A squash-merged branch is kept because its commits differ. Remove it yourself only if its last commit is the one the merged pull request ended on (`headRefOid`) and its folder has nothing else worth keeping.
6. **Leave it ready:** the main checkout is on the base branch, up to date and clean, with the checks passing.
7. **Report in a few lines:** what merged, what didn't and why, what was cleaned up, what waits on the user, and a one-line prompt for the next session. If something kept slowing this session down, suggest one fix, ideally a check.

Keep these for the user, listed once at the end: a production deploy or release, a merge that triggers one unless `CLAUDE.md` allows it, anything a client will see (leave it as a draft), a failing check, and changes you didn't make and can't explain. If a permission check refuses a step, leave its exact command ready and carry on.

"Just save it" or "don't merge" skips step 2 and any cleanup of unmerged work.

If `docs/agents/client-face.md` exists, draft its close-out. Post nothing.

## State file

```markdown
# State

Goal: <what is true when this project succeeds>

## In progress
- <piece>: <branch>, <last good commit>. Next: <step>. Spec: <path>

## Waiting on you
- <question>, with a recommendation

## Next
- <piece, in order>

## Ideas
- <date>: <idea>
```

Keep it under a page. A longer list of ideas or requests goes in `docs/backlog.md` (see `backlog`).
