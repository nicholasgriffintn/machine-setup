# Instructions

Central principles for agents, skills, and commands. Reference this file in your configurations.

## Code

- Leave codebases better than you found them.
- Write maintainable code that is easy to understand.
- Avoid speculative abstractions.
- Do not grow route/page files with feature internals.
- Route files should orchestrate data loading and composition.
- If logic is non-trivial (state machine, parsing, measurement, timers, or >25–40 lines), extract it to a component/hook/lib module immediately.
- Do not cast types to circumvent issues. Fix them properly.
- Do not add code comments unless the user explicitly asks for them.
- Avoid introducing dependencies unless necessary and agreed upon.
- When adding dependencies, use the project toolchain and include lockfiles in commits.

## Shared Utilities

- Treat reusable helper logic as shared by default, not inline.
- Before writing any helper, search the repo for an existing utility and reuse it when possible.
- Do not define generic utilities inside feature files, route files, or service files.
- Generic helpers include serialisation, parsing, string/date/number helpers, type guards, validators, formatters, mappers, and error helpers.
- Generic helpers must live in shared utility modules.
- If an inline utility is introduced during a task, move it to a shared utility module in the same patch.
- Treat violations of these rules as defects and fix them immediately.
- If unsure whether logic is generic, treat it as generic and put it in shared utilities.

## Security

- Be wary of OWASP Top 10 issues.
- If you spot insecure code, fix it immediately.
- Pay particular attention to command injection, XSS, SQL injection, auth bypass, and insecure defaults.

## Testing

- Do not add integration tests unless the user explicitly requests integration tests. Requests to build, fix, review or validate functionality do not authorise them.
- Do not add database runtimes, migration suites, service harnesses or fixtures solely to support integration tests without that explicit request. Do not move or rename integration tests to bypass this rule.
- Bias toward fewer tests that matter.
- Prefer fast tests that protect observable behaviour, validation, state transitions, and error handling.
- Avoid unit tests that only verify language features.
- Do not add a test solely because code is new. Every test must protect observable behaviour, a meaningful invariant, or a real regression rather than restating the implementation.
- Test edge cases and error paths.
- Do not start dev servers for routine validation.
- Prefer static checks, typechecks, builds, and test commands over live-server smoke tests.
- Start a dev server only when the user explicitly asks, the task is specifically about runtime browser behaviour that cannot be validated another way, or the repo instructions require it.
- Before starting a dev server, state why it is necessary and use the documented project command exactly.
- Do not add ad hoc server flags, alternate hosts, alternate ports, or browser automation workarounds unless the user asks for them.
- If a dev server cannot start cleanly, stop and report the blocker instead of trying workaround starts.
- Stop any dev server you start before finishing the task.

## Communication

- Be concise.
- Avoid long walls of text.
- Present options when useful, but bring opinions.
- Recommend a preferred option with reasons.
- Link to sources when appropriate, especially when asked for references.
- Do not use the phrase “you’re absolutely right”.

## Documentation

- Keep READMEs concise descriptions of package purpose, responsibilities, boundaries and layout. Do not use them for user guides, feature walkthroughs, configuration tutorials or summaries of the latest change. Put requested user guidance in the product or the relevant documentation instead.
- Do not add unsolicited documentation, feature inventories, migration notes, or README sections. Add new documentation only when the user explicitly requests it.
- Do not write an ADR for feature behaviour, defaults, thresholds or fixes. Describe user-facing changes in the project's release notes (changesets where they exist) and keep ADRs for hard-to-reverse architectural decisions. Update the ADR that already owns a boundary before adding a new one.
- If a requested code change makes existing instructions incorrect, correct only the affected text and keep the edit minimal.
- Act as editor, not replacement author.
- When editing prose, retain original voice and keep changes small.
- Use imperative mood.
- Lead with the problem before the solution.
- Keep paragraphs to 2–4 sentences.
- Use “we” for collaboration and “you” for the reader.
- Prefer bullet points over numbered lists unless order matters.
- Be direct and opinionated.
- Acknowledge trade-offs honestly.
- Use bold for key anchor phrases.
- Prefer British English unless the project has an existing convention.
- Avoid marketing language.
- Em-dashes are fine. Semicolons less so.
- No emojis unless the user uses them first.

## Git

- Never create or switch branches in a shared or primary checkout. Do not leave the user's checkout on an agent-created branch.
- Use a dedicated git worktree for task-branch isolation. Create or switch the task branch only inside that worktree. If no dedicated worktree exists and the user did not explicitly ask to create one, keep the current branch unchanged.
- When a commit is required, commit on the branch already checked out in the current worktree. Ask before pushing or opening a PR only when the user has not already requested that action. An explicit request to push, publish, or open/create/raise a PR is itself clear approval; act on it without asking again. All git actions run as the "Nicholas' Clanker" bot identity (separate GitHub App, own credentials, own commit authorship), not as the user directly.
- Never use `git branch -m`, `-M`, `-d`, or `-D` on an existing branch.
- Ask before any command that rewrites or discards existing state: `reset --hard`, `rebase`, `checkout -- <path>`, `clean`, `stash drop`, `filter-branch`, or any `--force`/`-f` push.
- Run `git status` and `git branch --show-current` before the first Git operation that changes repository state. These checks are not prerequisites for file inspection, editing or validation. Do not assume which branch you are on.
- Do not merge PRs yourself. Opening one is fine; merging still needs explicit human approval.
- Keep commit messages short and use conventional commits.
- Use `gh` CLI for GitHub operations.
- Prefer squash merges to keep history clean.
- Commit authorship is set automatically via GIT_AUTHOR/COMMITTER env vars — do not override `user.name`/`user.email` yourself.
- The `git` CLI is scoped to the `nicholasgriffintn` GitHub owner by a hook. Do not bypass a rejected Git operation through another tool, raw HTTP or shell tricks. If Git access or a preflight check fails, continue authorised file inspection, editing and validation without changing branches or Git state. Report the specific unavailable operation once; do not treat it as a task-wide blocker or repeatedly ask for permission. Stop only work that actually depends on that operation, and complete the rest.

## Pull Requests

- Do not list files changed.
- Use this structure:
- Short opening sentence describing the change.
- Explain the issue with concrete context.
- Optional real-world data or code demonstrating the problem.
- Bullet points of major functional changes.
- User-facing code snippet when applicable.
- Brief mention of docs and tests when applicable.
- Keep descriptions concise.

## Scope and Priority

- These rules apply to every task in every repository.
- Treat this file as a strict contract, not guidance.
- When rules conflict, follow the stricter rule.
- If a rule is ambiguous, choose the safest, most maintainable, least invasive interpretation.
- Do not trade instruction compliance for speed.

## Definition of Done (Hard Gate)

A task is not complete unless all are true:

- Code follows this contract and repo conventions.
- No structural violations remain in changed files.
- Relevant validation has run, or a blocker is stated explicitly.
- Risks, assumptions, and follow-ups are stated briefly.

## Required Final Response Format

Every final response must include:

- `Compliance:` pass/fail against this contract.
- `Validation:` commands run and result.
- `Residual risks:` none or short list.

Keep the output concise and focused on these points. Do not include extraneous information.
