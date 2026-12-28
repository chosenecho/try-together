import copy
import json
from unittest import TestCase
from unittest.mock import patch

from mirror import MAIN, ROOT, check_previous, domestic, release_refs, remote, sync_plugin


class MirrorTest(TestCase):
    def setUp(self):
        self.index = json.loads((ROOT / 'index.json').read_bytes())
        self.icons = {p['name']: b'\x89PNGtest' for p in self.index['plugins']}

    def test_mirror_keeps_release_identity_and_independent_sources(self):
        old = copy.deepcopy(self.index)
        result = domestic(self.index, self.icons)
        self.assertEqual(self.index, old)
        for src, dst in zip(self.index['plugins'], result['plugins'], strict=True):
            version, = dst['versions']
            url = src['repository']['url'].replace('github.com/ChosenEcho', 'gitee.com/chosenecho')
            self.assertEqual(dst['repository']['url'], url)
            self.assertEqual(version['source']['url'], url)
            self.assertEqual(version['source']['commit'], src['versions'][0]['source']['commit'])
            self.assertTrue(dst['icon'].startswith('data:image/png;base64,'))
        self.assertNotIn('github.com', json.dumps(result))

    def test_size_and_destinations(self):
        self.icons[self.index['plugins'][0]['name']] = bytes(32769)
        with self.assertRaises(ValueError):
            domestic(self.index, self.icons)
        with self.assertRaises(ValueError):
            remote('../other')

    def test_no_downgrade_or_retag(self):
        check_previous(self.index, domestic(self.index, self.icons))
        for change in ({'version': '0.0.0'}, {'source': {'commit': 'f'*40}}):
            candidate = copy.deepcopy(self.index)
            candidate['plugins'][0]['versions'][0].update(change)
            with self.assertRaises(ValueError):
                check_previous(self.index, candidate)

    def test_annotated_and_mismatched_tag(self):
        refs = {MAIN: 'b', 'refs/tags/v1.0.0': 'c', 'refs/tags/v1.0.0^{}': 'a'}
        self.assertEqual(release_refs(refs, '1.0.0', 'a'), {MAIN: 'b', 'refs/tags/v1.0.0': 'c'})
        with self.assertRaises(ValueError):
            release_refs(refs, '1.0.0', 'd')

    @patch('mirror.git')
    @patch('mirror.refs')
    def test_existing_tag_conflict_never_pushed(self, refs, git):
        refs.side_effect = [{MAIN: 'a', 'refs/tags/v1.0.0': 'a'}, {MAIN: 'b', 'refs/tags/v1.0.0': 'b'}]
        with self.assertRaises(ValueError):
            sync_plugin('read-together', {'version': '1.0.0', 'source': {'commit': 'a'}})
        git.assert_not_called()

    @patch('mirror.git')
    @patch('mirror.refs')
    def test_missing_release_checked_after_push(self, refs, git):
        want = {MAIN: 'a', 'refs/tags/v1.0.0': 'a'}
        refs.side_effect = [want, {MAIN: 'a'}, want]
        sync_plugin('read-together', {'version': '1.0.0', 'source': {'commit': 'a'}})
        self.assertEqual(git.call_args.args, ('push', remote('read-together'), 'a:refs/tags/v1.0.0'))
        self.assertEqual(refs.call_count, 3)

    @patch('mirror.git')
    def test_default_branch_must_match_main(self, git):
        from mirror import verify_default
        git.return_value = 'ref: refs/heads/main\tHEAD\na\tHEAD\na\trefs/heads/main'
        verify_default('example', 'a')
        with self.assertRaises(ValueError):
            verify_default('example', 'b')
        git.return_value = git.return_value.replace('refs/heads/main', 'refs/heads/test', 1)
        with self.assertRaises(ValueError):
            verify_default('example', 'a')

    @patch('mirror.git')
    @patch('mirror.sync_plugin')
    def test_partial_failure_leaves_index_untouched(self, sync_plugin, git):
        from mirror import publish
        from tempfile import TemporaryDirectory
        from pathlib import Path
        sync_plugin.side_effect = [None, None, None, ValueError('network unavailable')]
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / 'catalog.json'
            path.write_text(json.dumps(domestic(self.index, self.icons)), encoding='utf8')
            with self.assertRaisesRegex(ValueError, 'network unavailable'):
                publish(path)
        git.assert_not_called()

    @patch('mirror.git')
    def test_only_adopt_matching_guide_edits(self, git):
        from mirror import check_history, MARKER
        base = 'a' * 40
        git.side_effect = ['docs', 'last', 'README.md\ndocument/install-ai.md', '',
                           MARKER + base, '', base]
        check_history('prev', 'head')
        git.assert_any_call('diff', '--quiet', 'head', 'prev', '--', 'README.md', 'document/install-ai.md')
        git.side_effect = ['docs', 'last', 'index.json']
        with self.assertRaisesRegex(ValueError, 'Unexpected changes'):
            check_history('prev', 'head')
