# Instructions

Apply these principles to agents, skills and commands. Follow the user's task and repository instructions when they are more specific.

## Code and security

- Keep changes within the requested scope. Preserve user edits, existing architecture and observable behaviour; leave the affected code easier to understand.
- Search for an existing shared utility before adding reusable parsing, validation, formatting or mapping logic. Keep routes and pages focused on loading and composition; extract substantial feature logic.
- Fix concrete security problems you find, especially injection, authorisation bypass, exposed secrets and unsafe defaults.
- Avoid new dependencies and speculative abstractions. When a dependency is needed, use the project toolchain and update its lockfile.
- Do not add code comments unless the user asks for them. Fix types rather than casting around errors.

## Tests and documentation

- Test observable behaviour and meaningful edge cases. Add integration tests or their supporting runtimes only when the user explicitly requests them.
- Prefer static checks and existing tests for routine validation. Start a development server only for requested runtime behaviour that cannot be checked another way or when repository instructions require it; use the documented command and stop it before finishing.
- Keep READMEs concise descriptions of purpose, responsibilities, boundaries and layout. Add documentation only when requested or when a change makes existing instructions wrong. Retain the author's voice and use British English unless the project requires otherwise.

## Git and external actions

- Do not create or switch branches in a shared checkout. Use a dedicated worktree for task branches; otherwise leave the current branch unchanged.
- Check `git status` and `git branch --show-current` before the first Git operation that changes state. Preserve existing changes.
- Ask before rewriting or discarding state with `reset --hard`, `rebase`, `checkout -- <path>`, `clean`, `stash drop`, `filter-branch` or a force push. Do not rename or delete an existing branch.
- Push or open a PR when the user has requested it; otherwise ask first. Never merge a PR without explicit human approval.
- Commit on the current worktree branch with a short conventional message. Let the environment set authorship; do not override Git identity. Use `gh` for GitHub operations.
- Keep PR descriptions concise: explain the issue and functional changes, then mention relevant checks. Do not list changed files.

## Completion

- Report what changed, the checks run and their result, and any remaining risks or blocked work. Keep the response concise.
- End every response with `Compliance:`, `Validation:` and `Residual risks:` fields.
