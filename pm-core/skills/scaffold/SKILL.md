---
name: scaffold
description: "Set up a project for pm-core: a short CLAUDE.md, a state file and .gitignore lines, in a new folder or the current repo, plus the plugins its stack needs. Use when the user says \"scaffold\", \"new project\", \"set this repo up\" or \"add the vercel stack\"."
---

# Scaffold

Set up the least a project needs. Create no empty folders: each one appears when something is first written into it.

1. **Where.** `Acme` means a client project in `datacraft-Acme/`. "For me" or `self HomeLab` means `HomeLab/`. "Here" means the current repo. If it isn't clear, ask once. Never write into a new-project folder that already exists.
2. **Goal.** Ask what is true when this project succeeds, and what can't change (deadline, budget, technology, rules). One short exchange is enough.
3. **Files.** Copy `${CLAUDE_PLUGIN_ROOT}/template/` into a new folder, including the dotfiles, and fill in the angle brackets from the answers and the repo. In an existing repo, only add what is missing: the `CLAUDE.md` sections, `docs/state.md` and the `.gitignore` lines. Never overwrite or reorganize what is there. For a client project, also add the line "Keep a daily log in `docs/changelog/`." An older pm project keeps its `_pm/` and `docs/` as they are.
4. **Checks.** Put the real test and build commands in `CLAUDE.md`, and run them once to see that they work. If there are none yet, say so there.
5. **Git.** A new project gets `git init` and one commit. In an existing repo, commit only the files you added.
6. **Stack plugins.** `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/stacks.py" --root . detect` names the stacks it sees, and `list` shows them all. Confirm once with the user, then `apply <names>`. It edits only `enabledPlugins` in `.claude/settings.json`. Give the user the install commands it prints; don't run them.

Finish with what you created or changed, and suggest `shape` for the first piece of work.
