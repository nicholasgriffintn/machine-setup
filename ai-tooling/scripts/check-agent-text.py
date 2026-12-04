#!/usr/bin/env python3

import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote


ROOT = Path(__file__).resolve().parents[2]
LINK = re.compile(r'(?<!!)\[[^\]]+\]\(([^)]+)\)')
FRONTMATTER_FIELD = re.compile(r'^([a-z][a-z-]*):\s*(.+)$')
SKILL_PATH = re.compile(r'\.claude/skills/([\w-]+)')


def agent_text_files(root: Path):
    paths = [root / 'ai-tooling/INSTRUCTIONS.md', root / '.github/codex/review.md']
    for directory in ('ai-tooling/agents', 'ai-tooling/commands', 'ai-tooling/skills'):
        paths.extend(path for path in (root / directory).rglob('*.md')
                     if not any(part.startswith('.') or part == 'synced'
                                for part in path.relative_to(root / directory).parts))
    return sorted(path for path in paths if path.is_file())


def check_frontmatter(path: Path):
    lines = path.read_text().splitlines()
    if not lines or lines[0] != '---':
        return [f'{path}: missing frontmatter']
    try:
        end = lines.index('---', 1)
    except ValueError:
        return [f'{path}: unclosed frontmatter']
    fields = dict(match.groups() for line in lines[1:end] if (match := FRONTMATTER_FIELD.match(line)))
    issues = []
    if not fields.get('name'):
        issues.append(f'{path}: missing name')
    if not fields.get('description'):
        issues.append(f'{path}: missing description')
    return issues


def exact_local_path(parent: Path, target: str):
    current = parent
    for part in Path(target).parts:
        if part in ('.', ''):
            continue
        if part == '..':
            current = current.parent
            continue
        if not current.is_dir() or part not in {child.name for child in current.iterdir()}:
            return False
        current /= part
    return current.exists()


def check_links(path: Path):
    issues = []
    in_fence = False
    for number, line in enumerate(path.read_text().splitlines(), 1):
        if line.lstrip().startswith(('```', '~~~')):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        for target in LINK.findall(line):
            target = unquote(target.split('#', 1)[0])
            if not target or re.match(r'^[a-z][a-z0-9+.-]*:', target, re.I):
                continue
            if not exact_local_path(path.parent, target):
                issues.append(f'{path}:{number}: broken link {target}')
    return issues


def check_hook_targets(root: Path):
    issues = []
    for config in ('ai-tooling/claude-settings.json', 'ai-tooling/codex-hooks.json'):
        path = root / config
        hooks = json.loads(path.read_text())['hooks']
        for entries in hooks.values():
            for entry in entries:
                for hook in entry['hooks']:
                    command = hook['command']
                    match = re.search(r'~/\.(?:claude|codex)/hooks/scripts/([\w-]+\.(?:py|sh))', command)
                    if match and not (root / 'ai-tooling/hooks/scripts' / match.group(1)).is_file():
                        issues.append(f'{path}: missing hook script {match.group(1)}')
    return issues


def check_skill_paths(root: Path):
    issues = []
    paths = agent_text_files(root)
    paths.extend(path for path in (root / 'ai-tooling/skills').rglob('*.py')
                 if '.system' not in path.parts)
    for path in paths:
        for name in set(SKILL_PATH.findall(path.read_text())):
            if not (root / 'ai-tooling/skills' / name).is_dir():
                issues.append(f'{path}: unknown installed skill directory {name}')
    return issues


def check(root: Path):
    issues = []
    for path in agent_text_files(root):
        if path.name == 'SKILL.md':
            issues.extend(check_frontmatter(path))
        issues.extend(check_links(path))
    issues.extend(check_hook_targets(root))
    issues.extend(check_skill_paths(root))
    return issues


if __name__ == '__main__':
    failures = check(ROOT)
    for failure in failures:
        print(failure, file=sys.stderr)
    print(f'Checked {len(agent_text_files(ROOT))} agent-facing Markdown files')
    sys.exit(bool(failures))
