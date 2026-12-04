import contextlib
import importlib.util
import io
import json
import tempfile
import unittest
from pathlib import Path


SPEC = importlib.util.spec_from_file_location(
    'sync_vscode', Path(__file__).with_name('sync-vscode.py')
)
sync_vscode = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(sync_vscode)


class JsoncTest(unittest.TestCase):
    def test_preserves_string_contents_and_removes_real_trailing_commas(self):
        values = [',}', ',]', ',  }', ',\n]', '/* text */ // text',
                  'escaped " quote ,}', 'backslash \\ ,]']
        source = '{"values": [' + ','.join(map(json.dumps, values)) + ', /* end */ ], // array\n}'

        self.assertEqual(json.loads(sync_vscode.strip_jsonc(source)), {'values': values})

    def test_rejects_unterminated_block_comments(self):
        for source in ('{} /* unfinished', '{"value": 1, /* unfinished }'):
            with self.subTest(source=source):
                with self.assertRaises(json.JSONDecodeError):
                    sync_vscode.strip_jsonc(source)

    def test_comments_do_not_join_separate_tokens(self):
        with self.assertRaises(json.JSONDecodeError):
            json.loads(sync_vscode.strip_jsonc('{"value": 1/* gap */2}'))


class SettingsMergeTest(unittest.TestCase):
    def test_merge_preserves_local_values_backup_and_idempotence(self):
        with tempfile.TemporaryDirectory() as directory, contextlib.redirect_stdout(io.StringIO()):
            target = Path(directory) / 'settings.json'
            original = '{"local": ",}", "nested": {"old": true}, "theme": "old",}'
            target.write_text(original)
            baseline = {'theme': 'new', 'nested': {'new': True}}

            self.assertTrue(sync_vscode.apply_baseline(target, baseline, True))
            self.assertEqual(target.read_text(), original)
            self.assertFalse(target.with_suffix('.json.bak').exists())
            self.assertTrue(sync_vscode.apply_baseline(target, baseline, False))
            self.assertEqual(json.loads(target.read_text()), {'local': ',}', **baseline})
            self.assertEqual(target.with_suffix('.json.bak').read_text(), original)
            self.assertTrue(sync_vscode.apply_baseline(target, baseline, False))
            self.assertEqual(target.with_suffix('.json.bak').read_text(), original)

    def test_unterminated_comment_leaves_settings_untouched(self):
        with tempfile.TemporaryDirectory() as directory, contextlib.redirect_stderr(io.StringIO()), contextlib.redirect_stdout(io.StringIO()):
            target = Path(directory) / 'settings.json'
            original = '{"local": true} /* unfinished'
            target.write_text(original)

            self.assertFalse(sync_vscode.apply_baseline(target, {'theme': 'new'}, False))
            self.assertEqual(target.read_text(), original)
            self.assertFalse(target.with_suffix('.json.bak').exists())


if __name__ == '__main__':
    unittest.main()
