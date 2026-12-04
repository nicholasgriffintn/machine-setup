import importlib.util
import tempfile
import unittest
from pathlib import Path


MODULE_PATH = Path(__file__).with_name('check-agent-text.py')
SPEC = importlib.util.spec_from_file_location('check_agent_text', MODULE_PATH)
CHECKER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CHECKER)


class AgentTextCheckTest(unittest.TestCase):
    def test_local_links_require_exact_case(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'REFERENCE.md').write_text('content')
            page = root / 'SKILL.md'
            page.write_text('[reference](reference.md)')
            self.assertEqual(1, len(CHECKER.check_links(page)))
            page.write_text('[reference](REFERENCE.md)')
            self.assertEqual([], CHECKER.check_links(page))

    def test_missing_hook_target_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            tooling = root / 'ai-tooling'
            tooling.mkdir()
            hook = {'hooks': {'PreToolUse': [{'hooks': [
                {'command': 'python3 ~/.codex/hooks/scripts/missing.py'}
            ]}]}}
            import json
            for name in ('claude-settings.json', 'codex-hooks.json'):
                (tooling / name).write_text(json.dumps(hook))
            self.assertEqual(2, len(CHECKER.check_hook_targets(root)))

    def test_stale_installed_skill_path_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            skill = root / 'ai-tooling/skills/diagram'
            skill.mkdir(parents=True)
            (skill / 'SKILL.md').write_text('Run from .claude/skills/old-name.')
            self.assertEqual(1, len(CHECKER.check_skill_paths(root)))


if __name__ == '__main__':
    unittest.main()
