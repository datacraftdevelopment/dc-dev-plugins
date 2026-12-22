from pathlib import Path
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import unittest

ROOT = Path(__file__).resolve().parents[1]
PM = ROOT / 'pm'
CORE = ROOT / 'pm-core'
CLEANUP = CORE / 'scripts/cleanup.py'

MAIN_SKILLS = {'shape', 'map', 'lead', 'land', 'handoff'}
EXTRAS = {'backlog', 'second-opinion', 'scaffold', 'design-handoff', 'glossary', 'organize', 'okf', 'ui-test',
          'gate-hooks', 'credential-guard'}


def git(cwd, *args):
    return subprocess.run(['git', '-C', str(cwd), *args], capture_output=True, text=True, check=True).stdout.strip()


class PluginTests(unittest.TestCase):
    def test_registered(self):
        manifest = json.loads((CORE / '.claude-plugin/plugin.json').read_text())
        self.assertEqual(manifest['name'], 'pm-core')
        market = json.loads((ROOT / '.claude-plugin/marketplace.json').read_text())
        entry = next(p for p in market['plugins'] if p['name'] == 'pm-core')
        self.assertEqual(entry['source'], './pm-core')

    def test_skill_set(self):
        paths = list((CORE / 'skills').glob('*/SKILL.md'))
        self.assertEqual({p.parent.name for p in paths}, MAIN_SKILLS | EXTRAS)
        for path in paths:
            self.assertRegex(path.read_text(), rf'(?m)^name: {path.parent.name}$')

    def test_core_stays_small_and_calm(self):
        for name in MAIN_SKILLS:
            text = (CORE / f'skills/{name}/SKILL.md').read_text()
            self.assertLess(len(text.split()), 800, name)
            self.assertNotRegex(text, r'\b(MUST|NEVER|ALWAYS|CRITICAL|IMPORTANT)\b', name)

    def test_references_resolve(self):
        for path in CORE.rglob('*.md'):
            text = path.read_text()
            self.assertNotRegex(text, r'(?<![\w-])(pm|pm-sp|superpowers):[a-z]', path)
            for name in re.findall(r'pm-core:([a-z-]+)', text):
                self.assertIn(name, MAIN_SKILLS | EXTRAS, path)
            for rel in re.findall(r'\$\{CLAUDE_PLUGIN_ROOT\}/([\w./-]+)', text):
                self.assertTrue((CORE / rel).exists(), f'{path}: {rel}')

    def test_copies_match_their_source(self):
        for rel in ['hooks/credential-guard.sh', 'hooks/hooks.json', 'scripts/credential_guard.py',
                    'scripts/credential_policy.py', 'scripts/credential-policy.json',
                    'scripts/install_gates.py', 'scripts/stacks.py', 'stacks.json', 'kit/sdlc_gate.py',
                    'kit/gates.starter.json', 'skills/gate-hooks/SKILL.md']:
            self.assertEqual((CORE / rel).read_bytes(), (PM / rel).read_bytes(), rel)

    def test_okf_follows_current_spec(self):
        text = (CORE / 'skills/okf/SKILL.md').read_text()
        example = text.split('```markdown')[1].split('```')[0]
        for key in ['generated:', 'sources:', '[^ddr]']:
            self.assertIn(key, example)
        for retired in ['timestamp:', '# Citations']:
            self.assertNotIn(retired, example)

    def test_needs_no_other_plugin(self):
        self.assertNotIn('dependencies', json.loads((CORE / '.claude-plugin/plugin.json').read_text()))
        for name in MAIN_SKILLS:
            self.assertNotRegex((CORE / f'skills/{name}/SKILL.md').read_text(), r'(?i)ringer|codex', name)
        for name in ['second-opinion', 'ui-test']:
            self.assertRegex((CORE / f'skills/{name}/SKILL.md').read_text(), r'Without Ringer', name)

    def test_no_runway(self):
        for path in (CORE / 'skills').rglob('*.md'):
            self.assertNotRegex(path.read_text(), r'(?i)runway', path)

    def test_a_meeting_is_planned_from_its_transcript(self):
        text = (CORE / 'skills/backlog/SKILL.md').read_text()
        self.assertIn('Pull the full transcript every time', text)
        self.assertIn("If the transcript can't be reached, stop before planning", text)

    def test_nested_sessions_name_a_model(self):
        text = (CORE / 'skills/lead/SKILL.md').read_text()
        self.assertIn('claude --bg --model <sonnet|opus>', text)
        self.assertIn("don't merge", text)

    def test_credential_guard_suite(self):
        result = subprocess.run(['bash', str(CORE / 'hooks/test-credential-guard.sh')], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout[-2000:])


class CleanupTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dir = Path(self.tmp.name).resolve()
        self.origin = self.dir / 'origin.git'
        self.repo = self.dir / 'repo'
        subprocess.run(['git', 'init', '-q', '--bare', '-b', 'main', str(self.origin)], check=True)
        subprocess.run(['git', 'init', '-q', '-b', 'main', str(self.repo)], check=True)
        git(self.repo, 'config', 'user.email', 'test@example.com')
        git(self.repo, 'config', 'user.name', 'Test')
        git(self.repo, 'config', 'commit.gpgsign', 'false')
        git(self.repo, 'remote', 'add', 'origin', str(self.origin))
        (self.repo / '.gitignore').write_text('*.local\nnode_modules/\nbuild/\n')
        git(self.repo, 'add', '.gitignore')
        git(self.repo, 'commit', '-qm', 'start')
        git(self.repo, 'push', '-q', '-u', 'origin', 'main')

    def branch(self, name, merged=True):
        tree = self.dir / f'tree-{name}'
        git(self.repo, 'worktree', 'add', '-q', '-b', name, str(tree))
        (tree / f'{name}.txt').write_text(name)
        git(tree, 'add', f'{name}.txt')
        git(tree, 'commit', '-qm', name)
        git(tree, 'push', '-q', '-u', 'origin', name)
        if merged:
            git(self.repo, 'merge', '-q', '--no-ff', '-m', f'merge {name}', name)
            git(self.repo, 'push', '-q', 'origin', 'main')
        return tree

    def clean(self, *args, cwd=None):
        result = subprocess.run([sys.executable, str(CLEANUP), '--root', str(self.repo), '--base', 'origin/main', *args],
                                capture_output=True, text=True, cwd=cwd or self.repo)
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def why(self, report, branch):
        return next(k['why'] for k in report['kept'] if k.get('branch') == branch)

    def branches(self):
        return git(self.repo, 'for-each-ref', '--format=%(refname:short)', 'refs/heads').split()

    def test_removes_folder_branch_and_remote(self):
        tree = self.branch('done')
        report = self.clean('--mine', 'done', '--remote', '--apply')
        self.assertEqual([r['branch'] for r in report['removed']], ['done'])
        self.assertFalse(tree.exists())
        self.assertEqual(self.branches(), ['main'])
        self.assertEqual(git(self.repo, 'ls-remote', '--heads', 'origin', 'done'), '')

    def test_lists_without_apply(self):
        tree = self.branch('done')
        report = self.clean('--mine', 'done')
        self.assertEqual([r['branch'] for r in report['would_remove']], ['done'])
        self.assertTrue(tree.exists())

    def test_keeps_unmerged_work(self):
        tree = self.branch('half', merged=False)
        report = self.clean('--mine', 'half', '--remote', '--apply')
        self.assertIn('not in origin/main', self.why(report, 'half'))
        self.assertTrue(tree.exists())

    def test_keeps_uncommitted_and_untracked_files(self):
        tree = self.branch('dirty')
        (tree / 'note.txt').write_text('not saved')
        self.assertIn('uncommitted', self.why(self.clean('--mine', 'dirty', '--apply'), 'dirty'))
        self.assertTrue((tree / 'note.txt').exists())

    def test_ignored_files(self):
        tree = self.branch('ignored')
        (tree / 'node_modules').mkdir()
        (tree / 'node_modules/x.js').write_text('x')
        (tree / 'env.local').write_text('A=1')
        self.assertIn('env.local', self.why(self.clean('--mine', 'ignored', '--apply'), 'ignored'))
        self.assertTrue(tree.exists())
        (self.repo / 'env.local').write_text('A=1')  # now a copy exists in the main checkout
        self.assertEqual(len(self.clean('--mine', 'ignored', '--apply')['removed']), 1)
        self.assertFalse(tree.exists())

    def test_a_build_folder_is_not_assumed_disposable(self):
        tree = self.branch('built')
        (tree / 'build').mkdir()
        for n in range(7):
            (tree / f'build/{n}.dmg').write_text('signed, exists nowhere else')
        why = self.why(self.clean('--mine', 'built', '--apply'), 'built')
        self.assertIn('build/0.dmg', why)
        self.assertIn('2 more', why)
        self.assertTrue(tree.exists())

    def test_keeps_a_folder_a_process_is_running_in(self):
        tree = self.branch('live')
        server = subprocess.Popen([sys.executable, '-c', 'print(1, flush=True); input()'], cwd=tree,
                                  stdin=subprocess.PIPE, stdout=subprocess.PIPE)
        self.addCleanup(lambda: (server.communicate(b'\n'), None))
        server.stdout.readline()
        self.assertIn('running', self.why(self.clean('--mine', 'live', '--apply'), 'live'))
        self.assertTrue(tree.exists())

    def test_keeps_locked_and_current_folder(self):
        locked, here = self.branch('locked'), self.branch('here')
        git(self.repo, 'worktree', 'lock', str(locked))
        report = self.clean('--mine', 'locked', 'here', '--apply', cwd=here)
        self.assertIn('locked', self.why(report, 'locked'))
        self.assertIn('inside', self.why(report, 'here'))
        self.assertTrue(locked.exists() and here.exists())

    def test_old_leftovers_go_and_new_ones_stay(self):
        self.branch('leftover')
        self.assertIn('last day', self.why(self.clean('--old', '--apply'), 'leftover'))
        # A session that just started has no commits yet and also looks merged.
        git(self.repo, 'branch', 'fresh')
        past = time.time() - 3 * 24 * 60 * 60
        tree = self.dir / 'tree-leftover'
        log = self.repo / '.git/logs/refs/heads/leftover'
        log.write_text(re.sub(r'> \d{10} ', f'> {int(past)} ', log.read_text()))
        for path in [tree, self.repo / '.git/worktrees/tree-leftover/index']:
            os.utime(path, (past, past))
        report = self.clean('--old', '--apply')
        self.assertEqual([r['branch'] for r in report['removed']], ['leftover'])
        self.assertIn('fresh', self.branches())

    def test_old_works_without_a_reflog(self):
        past = time.time() - 3 * 24 * 60 * 60
        git(self.repo, 'branch', 'fresh')
        when = f'{int(past)} +0000'
        commit = subprocess.run(['git', '-C', str(self.repo), 'commit-tree', 'HEAD^{tree}', '-p', 'HEAD', '-m', 'old'],
                                env={**os.environ, 'GIT_AUTHOR_DATE': when, 'GIT_COMMITTER_DATE': when},
                                capture_output=True, text=True, check=True).stdout.strip()
        git(self.repo, 'branch', 'copied', commit)
        git(self.repo, 'merge', '-q', '--no-ff', '-m', 'merge copied', 'copied')
        git(self.repo, 'push', '-q', 'origin', 'main')
        for name in ['fresh', 'copied']:
            (self.repo / f'.git/logs/refs/heads/{name}').write_text('')
        for path in ['refs/heads/copied', 'logs/refs/heads/copied']:
            os.utime(self.repo / '.git' / path, (past, past))
        report = self.clean('--old', '--apply')
        self.assertEqual([r['branch'] for r in report['removed']], ['copied'])
        self.assertIn('last day', self.why(report, 'fresh'))

    def test_old_keeps_long_lived_branches(self):
        git(self.repo, 'branch', 'develop')
        self.assertIn('on purpose', self.why(self.clean('--old', '--apply'), 'develop'))
        self.assertIn('develop', self.branches())

    def test_keeps_remote_with_newer_commits(self):
        tree = self.branch('ahead')
        (tree / 'more.txt').write_text('more')
        git(tree, 'add', 'more.txt')
        git(tree, 'commit', '-qm', 'more')
        git(tree, 'push', '-q')
        git(tree, 'reset', '-q', '--hard', 'HEAD~1')
        report = self.clean('--mine', 'ahead', '--remote', '--apply')
        self.assertIn('not in origin/main', self.why(report, 'origin/ahead'))
        self.assertNotEqual(git(self.repo, 'ls-remote', '--heads', 'origin', 'ahead'), '')

    def test_never_removes_base(self):
        self.assertIn('base', self.why(self.clean('--mine', 'main', '--apply'), 'main'))
        self.assertEqual(self.branches(), ['main'])


class InUseTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.repo = Path(self.tmp.name).resolve() / 'repo'
        subprocess.run(['git', 'init', '-q', '-b', 'main', str(self.repo)], check=True)
        git(self.repo, '-c', 'user.name=Test', '-c', 'user.email=test@example.com', '-c', 'commit.gpgsign=false',
            'commit', '-q', '--allow-empty', '-m', 'start')
        self.tree = self.repo.parent / 'tree'
        git(self.repo, 'worktree', 'add', '-q', '-b', 'side', str(self.tree))

    def call(self, *args, cwd=None):
        result = subprocess.run([sys.executable, str(CORE / 'scripts/in_use.py'), *args], capture_output=True,
                                text=True, cwd=cwd or self.repo)
        return result.returncode, json.loads(result.stdout)

    def test_one_session_at_a_time_across_worktrees(self):
        self.assertEqual(self.call('take', 'Sales.fmp12', '--by', 'one')[0], 0)
        code, answer = self.call('take', 'db/sales', '--by', 'two', cwd=self.tree)
        self.assertEqual((code, answer['in_use']['by']), (1, 'one'))
        self.assertEqual(self.call('take', 'Sales', '--by', 'one')[0], 0)
        self.assertEqual(self.call('take', 'Billing', '--by', 'two')[0], 0)
        self.assertEqual(git(self.repo, 'status', '--porcelain'), '')

    def test_only_the_holder_frees_it(self):
        self.call('take', 'Sales', '--by', 'one')
        self.call('take', 'Billing', '--by', 'two')
        self.assertEqual(self.call('free', 'Sales', '--by', 'two')[0], 1)
        self.assertEqual(self.call('free', '--all', '--by', 'one')[0], 0)
        self.assertEqual([c['by'] for c in self.call('list', cwd=self.tree)[1]], ['two'])
        self.assertEqual(self.call('take', 'Sales', '--by', 'two')[0], 0)

    def test_a_race_has_one_winner(self):
        racers = [subprocess.Popen([sys.executable, str(CORE / 'scripts/in_use.py'), 'take', 'Sales', '--by', str(n)],
                                   cwd=self.repo, stdout=subprocess.DEVNULL) for n in range(8)]
        self.assertEqual(sorted(r.wait() for r in racers), [0] + [1] * 7)


if __name__ == '__main__':
    unittest.main()
