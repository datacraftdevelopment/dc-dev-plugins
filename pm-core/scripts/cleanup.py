#!/usr/bin/env python3
"""Remove finished worktrees and branches without losing work.

cleanup.py --root <repo> --base <branch>                     list, change nothing
cleanup.py --root <repo> --base <branch> --apply --mine a b  remove these branches
    --old       also remove leftovers nobody has touched for a day
    --remote    also delete the --mine branches on origin

A branch goes only when every commit on it is already in the base. Its worktree
goes only when it is clean, unlocked, no process is running in it, and it holds
no ignored file that exists nowhere else. Everything kept is listed with a reason.
Nothing is ever forced.
"""
import argparse
import filecmp
import json
from pathlib import Path
import re
import subprocess
import sys
import time

DAY = 24 * 60 * 60
# Ignored files that only a tool writes, so an install or a run recreates them. Names like build, dist
# and target are left out: they can hold a signed release or a file someone put there.
REBUILT = {'node_modules', '.venv', '__pycache__', '.pytest_cache', '.mypy_cache', '.ruff_cache',
           '.build', '.next', '.turbo', 'DerivedData', '.DS_Store'}

# Long-lived branches are often fully merged without being finished. Only --mine removes one.
LONG_LIVED = re.compile(r'(main|master|trunk|dev|develop|staging|production|prod|gh-pages|release([/-].*)?)$')


def git(cwd, *args, check=True):
    result = subprocess.run(['git', '--no-optional-locks', '-C', str(cwd), *args], capture_output=True, text=True)
    if check and result.returncode:
        raise RuntimeError(result.stderr.strip() or f'git {args[0]} failed')
    return result


def worktrees(root):
    """The main checkout first, then each linked worktree."""
    entries = []
    for block in git(root, 'worktree', 'list', '--porcelain').stdout.strip().split('\n\n'):
        entry = {'locked': False, 'branch': None}
        for line in block.splitlines():
            key, _, value = line.partition(' ')
            if key == 'worktree':
                entry['path'] = Path(value)
            elif key == 'branch':
                entry['branch'] = value.removeprefix('refs/heads/')
            elif key == 'locked':
                entry['locked'] = True
        entries.append(entry)
    return entries


def only_copy(tree, main):
    """Ignored files in the worktree that a rebuild or the main checkout can't replace."""
    out = git(tree, 'ls-files', '--others', '--ignored', '--exclude-standard', '-z').stdout
    found = []
    for name in filter(None, out.split('\0')):
        if REBUILT & set(Path(name).parts) or name.endswith('.pyc'):
            continue
        here, there = tree / name, main / name
        if not (here.is_file() and there.is_file() and filecmp.cmp(here, there, shallow=False)):
            found.append(name)
    return found


def folders_in_use():
    """The current folder of every process we can see, or None when lsof can't say."""
    try:
        out = subprocess.run(['lsof', '-n', '-P', '-w', '-d', 'cwd', '-Fn'], capture_output=True, text=True,
                             errors='replace', timeout=60).stdout
    except (OSError, subprocess.TimeoutExpired):
        return None
    # lsof exits 1 for harmless reasons. It always sees this process, so no output means it failed.
    return [Path(line[1:]) for line in out.splitlines() if line.startswith('n/')] or None


def last_touched(root, branch, tree):
    # %gd is when the branch last moved here; a commit's own date can be older.
    moved = git(root, 'reflog', 'show', '-1', '--date=unix', '--format=%gd', f'refs/heads/{branch}', '--',
                check=False).stdout
    when = re.search(r'@\{(\d+)\}', moved)
    if when:
        times = [int(when[1])]
    else:
        # The reflog can be empty or gone, for example after the repo was copied. Then use the newest of
        # the tip commit's date and the branch's own files, which are new when the branch is.
        times = [int(git(root, 'log', '-1', '--format=%ct', f'refs/heads/{branch}', '--').stdout)]
        for name in (f'refs/heads/{branch}', f'logs/refs/heads/{branch}'):
            path = Path(root) / git(root, 'rev-parse', '--git-path', name).stdout.strip()
            if path.exists():
                times.append(path.stat().st_mtime)
    if tree:
        index = Path(git(tree, 'rev-parse', '--absolute-git-dir').stdout.strip()) / 'index'
        times += [p.stat().st_mtime for p in (index, tree) if p.exists()]
    return max(times)


def reason_to_keep(root, main, base, branch, tree, in_use, named):
    if git(root, 'merge-base', '--is-ancestor', f'refs/heads/{branch}', base, check=False).returncode:
        return f'has commits that are not in {base}'
    if not tree:
        return None
    path = tree['path']
    if not path.exists():
        return None
    if tree['locked']:
        return 'its folder is locked, so something may be using it'
    if Path.cwd().resolve().is_relative_to(path.resolve()):
        return 'this session is inside its folder'
    if in_use is None and not named:
        return "can't tell whether a session is running in its folder, because lsof didn't answer"
    if any(folder.is_relative_to(path.resolve()) for folder in in_use or []):
        return 'a session or server is running in its folder'
    if git(path, 'status', '--porcelain').stdout.strip():
        return 'its folder has uncommitted changes'
    lonely = only_copy(path, main)
    if lonely:
        return 'its folder has ignored files found nowhere else: ' + ', '.join(lonely[:5]) + (
            f' and {len(lonely) - 5} more' if len(lonely) > 5 else '')
    return None


def run(root, base, mine=(), old=False, remote=False, apply=False):
    git(root, 'rev-parse', '--verify', f'{base}^{{commit}}')
    trees = worktrees(root)
    main = trees[0]['path']
    by_branch = {t['branch']: t for t in trees[1:] if t['branch']}
    in_main = trees[0]['branch']
    local = git(root, 'for-each-ref', '--format=%(refname:short)', 'refs/heads').stdout.split()
    report = {'removed': [], 'would_remove': [], 'kept': [], 'missing': [b for b in mine if b not in local]}
    in_use = folders_in_use()
    base_name = base.removeprefix('refs/heads/').removeprefix('origin/')
    for branch in local:
        if branch in {base_name, in_main}:
            if branch in mine:
                report['kept'].append({'branch': branch, 'why': 'it is the base branch or the main checkout is on it'})
            continue
        tree = by_branch.get(branch)
        item = {'branch': branch, **({'folder': str(tree['path'])} if tree else {})}
        why = reason_to_keep(root, main, base, branch, tree, in_use, branch in mine)
        if not why and branch not in mine:
            if not old:
                why = 'finished, but not named'
            elif LONG_LIVED.match(branch):
                why = 'its name says it is kept on purpose'
            elif time.time() - last_touched(root, branch, tree and tree['path'].exists() and tree['path']) < DAY:
                why = 'finished, but touched in the last day, so a session may be using it'
        if why:
            report['kept'].append({**item, 'why': why})
            continue
        if not apply:
            report['would_remove'].append(item)
            continue
        try:
            if tree and tree['path'].exists():
                git(root, 'worktree', 'remove', str(tree['path']))
            elif tree:
                git(root, 'worktree', 'prune')
            # The commits are in the base (checked above), but -d compares with the
            # current branch or upstream, so delete the ref at the commit we checked.
            tip = git(root, 'rev-parse', f'refs/heads/{branch}').stdout.strip()
            if git(root, 'merge-base', '--is-ancestor', tip, base, check=False).returncode:
                raise RuntimeError('it gained commits while cleaning up')
            git(root, 'update-ref', '-d', f'refs/heads/{branch}', tip)
            git(root, 'config', '--remove-section', f'branch.{branch}', check=False)
            report['removed'].append(item)
        except RuntimeError as error:
            report['kept'].append({**item, 'why': str(error)})
            continue
        if remote and branch in mine:
            remove_remote(root, base, branch, item, report)
    for tree in trees[1:]:
        if not tree['branch']:
            report['kept'].append({'folder': str(tree['path']), 'why': 'its folder is on no branch; check it by hand'})
    return report


def remove_remote(root, base, branch, item, report):
    found = git(root, 'ls-remote', '--heads', 'origin', f'refs/heads/{branch}', check=False)
    if found.returncode or not found.stdout.strip():
        return
    tip = found.stdout.split()[0]
    if git(root, 'merge-base', '--is-ancestor', tip, base, check=False).returncode:
        report['kept'].append({'branch': f'origin/{branch}', 'why': f'has commits that are not in {base}'})
        return
    # The lease makes origin refuse if someone pushed since the check.
    done = git(root, 'push', f'--force-with-lease=refs/heads/{branch}:{tip}', 'origin', f':refs/heads/{branch}',
               check=False)
    if done.returncode:
        report['kept'].append({'branch': f'origin/{branch}', 'why': done.stderr.strip()})
    else:
        item['remote'] = True


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--root', default='.')
    parser.add_argument('--base', required=True, help='for example origin/main, fetched after the merge')
    parser.add_argument('--mine', nargs='*', default=[], metavar='BRANCH')
    parser.add_argument('--old', action='store_true')
    parser.add_argument('--remote', action='store_true')
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    try:
        report = run(Path(args.root).resolve(), args.base, args.mine, args.old, args.remote, args.apply)
    except (RuntimeError, OSError) as error:
        print(f'cleanup: {error}', file=sys.stderr)
        return 1
    print(json.dumps(report, indent=2))
    return 0


if __name__ == '__main__':
    sys.exit(main())
