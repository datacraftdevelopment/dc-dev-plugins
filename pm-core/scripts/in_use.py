#!/usr/bin/env python3
"""Let one session at a time change something that can't be merged.

in_use.py take <thing> --by <session>    claim it; exit 1 if another session has it
in_use.py free <thing> --by <session>    give it back
in_use.py free --all --by <session>      give back everything this session holds
in_use.py list                           who has what

A thing is a FileMaker file, a live database, a simulator: whatever two sessions
would break by changing at once. Claims live in the shared git folder, so every
worktree of the repo sees them and none is ever committed. They cover this
computer only.
"""
import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time


def folder(root):
    out = subprocess.run(['git', '-C', str(root), 'rev-parse', '--git-common-dir'], capture_output=True, text=True)
    if out.returncode:
        raise RuntimeError('not in a git repository')
    return (Path(root) / out.stdout.strip()).resolve() / 'in-use'


def key(thing):
    """The same file is one thing however it is written: Sales, sales.fmp12, db/Sales.fmp12."""
    name = re.sub(r'\.fmp12$', '', Path(thing.strip()).name, flags=re.I).lower()
    name = re.sub(r'[^\w.-]+', '-', name).strip('-.')
    if not name:
        raise RuntimeError('name the thing to claim')
    return name


def read(path):
    try:
        return json.loads(path.read_text())
    except FileNotFoundError:
        return None
    except ValueError:  # being written right now, or damaged: treat it as taken
        return {'thing': path.stem, 'by': 'unknown', 'since': 'unknown'}


def take(claims, thing, by):
    claims.mkdir(exist_ok=True)
    path = claims / f'{key(thing)}.json'
    claim = {'thing': thing, 'by': by, 'since': time.strftime('%Y-%m-%d %H:%M')}
    try:
        # Only one of two sessions asking at the same moment can create the file.
        handle = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    except FileExistsError:
        held = read(path)
        return held is not None and held['by'] == by, held
    with os.fdopen(handle, 'w') as file:
        json.dump(claim, file)
    return True, claim


def free(claims, by, thing=None):
    """What was given back, and what stays because another session holds it."""
    paths = [claims / f'{key(thing)}.json'] if thing else sorted(claims.glob('*.json'))
    freed, kept = [], []
    for path in paths:
        held = read(path)
        if held and held['by'] == by:
            path.unlink()
            freed.append(held)
        elif held and thing:
            kept.append(held)
    return freed, kept


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('action', choices=['take', 'free', 'list'])
    parser.add_argument('thing', nargs='?')
    parser.add_argument('--by')
    parser.add_argument('--all', action='store_true')
    parser.add_argument('--root', default='.')
    args = parser.parse_args()
    if args.action != 'list' and (not args.by or bool(args.thing) == args.all or (args.all and args.action == 'take')):
        parser.error('take needs a thing and --by; free needs a thing or --all, and --by')
    try:
        claims = folder(args.root)
        if args.action == 'take':
            ok, claim = take(claims, args.thing, args.by)
            answer = {'taken' if ok else 'in_use': claim}
            if not ok:
                answer['next'] = ('Work on something else or wait. If that session is no longer running, tell the '
                                  'user, then free it with its own name in --by.')
            print(json.dumps(answer))
            return 0 if ok else 1
        if args.action == 'free':
            freed, kept = free(claims, args.by, args.thing)
            print(json.dumps({'freed': freed, 'held_by_others': kept}))
            return 1 if kept else 0
        print(json.dumps([read(p) for p in sorted(claims.glob('*.json'))], indent=2))
        return 0
    except (RuntimeError, OSError) as error:
        print(f'in_use: {error}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
