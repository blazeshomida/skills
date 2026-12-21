# Reach for it when

One line per skill in this collection: the moment in the work when it helps. Pick by the moment, not by keywords, and use one or two skills rather than many. Each skill's own `SKILL.md` description states its boundaries. The project's AGENTS.md and the user's explicit instructions take precedence.

Skills marked user-invoked run only when started by name in Claude Code (for example `/skill-picker`); other hosts read their `SKILL.md` directly. The rest can load on their own when their description matches the task.

Paths below are relative to the collection's `skills/` directory.

## Planning and deciding

- `grilling`: a plan, design or idea still has open decisions, and you want them settled one round at a time before anyone builds.
- `grill-with-docs` (user-invoked): the same grilling, but each settled term and hard-to-reverse decision should land in the repository's glossary and decision records as it settles.
- `linear-planning` (user-invoked): a plan is settled and you want it written up as a spec, Linear tickets with blocking relations, or both.
- `product-design`: deciding what should exist, for whom and where it lives: scope, user workflows, navigation, priorities, requirements.
- `software-design`: choosing module boundaries, a public API, names or an abstraction, or comparing a structural change with a simpler one.
- Glossary and decision records (part of `software-design`, in `software-design/references/domain-model.md`): terms keep drifting between people, code and docs, or a hard-to-reverse decision should be written down as an ADR.

## Building

- `code-safety`: parsing untrusted input, removing an unsafe cast, making invalid states unrepresentable, or deciding how a failure is handled.
- `testing`: writing a test first, adding a regression test for a bug, finding coverage gaps or designing property-based tests.
- `refactoring`: restructuring existing code without changing what it does, often to prepare for a feature.
- `debugging`: something fails, flakes, regresses or slows down and the cause is not yet known.
- `code-documentation`: writing or reviewing comments, docstrings, JSDoc, Rustdoc, API contracts or examples.
- `javascript`: runtime behaviour in JS or TS code: modules, promises and concurrency, errors, absence, iteration, mutation.
- `typescript`: type-level work: type models, public signatures, narrowing, generics, discriminated unions, compiler settings.
- `python`: Python-specific API, typing, dataclass, exception or resource-lifetime decisions.
- `rust`: ownership, lifetimes, traits, enums, `Result` and `Option`, visibility, unsafe code or FFI.

## Reviewing

- `code-review`: assessing a diff, commit or pull request for defects, regressions and readiness to merge.
- `design-review`: critiquing screenshots, a prototype or a built interface for usability, consistency, interaction and accessibility.

## Shipping

- `git-commit`: deciding commit boundaries and writing commit messages in the repository's format.
- `git-worktree`: working on several branches at once, untangling a dirty checkout, rebasing a topic branch or cleaning up after a merge.
- `pull-request`: opening, describing, updating, assessing readiness of or merging a pull request.
- `release`: version impact, changelogs, Changesets, prereleases, tags and publishing.

## Project infrastructure

- `project-setup`: starting or restructuring a repository, choosing runtime and tooling, development commands or writing AGENTS.md.
- `dependency-management`: adding, upgrading, auditing or removing a dependency or toolchain, lockfiles and supply-chain risk.
- `ci-cd`: designing or fixing pipelines, automated checks, caches, workflow permissions and deployment gates.

## Design

- `digital-product-design`: a new application, redesign or end-to-end prototype that needs several design disciplines coordinated.
- `visual-design`: hierarchy, typography, spacing, density, colour, tokens, themes and component appearance.
- `interaction-design`: how controls, navigation transitions, forms, dialogs, command palettes, gestures, focus and motion behave.
- `accessibility`: WCAG, semantic HTML, keyboard and focus, contrast, assistive technology, touch targets, reduced motion.
- `web-ui`: turning visual and interaction intent into HTML, CSS, Tailwind or shadcn/ui components and layouts.
- `data-visualization`: charts, dashboards, scales, encodings, uncertainty and accessible data presentation.

## Meta

- `skill-development`: creating, revising, auditing or evaluating a skill.
- `skill-picker` (user-invoked): you are not sure which of these fits what you are doing.
- `handoff` (user-invoked): work is moving to another session, assistant or person, and they need a document they can continue from without this conversation.

## Common pairings

- Settle, then build: `grilling` (or `grill-with-docs` to record as you go), then `linear-planning` to turn the decisions into tickets, then `software-design` and `testing`.
- Fix a bug: `debugging`, then `testing` for the regression test, then `git-commit`.
- Change untested code: `testing` for characterization tests, then `refactoring`, then the feature.
- Pass work on: finish the step in hand, then `handoff`, led by the Linear issue.
- Ship a change: `git-commit`, then `pull-request`; `code-review` before merging.
- Build a screen: `product-design`, `interaction-design`, `visual-design`, `web-ui`, then `accessibility` and `design-review`.

Routine edits, quick lookups and one-line fixes need no skill.

When a skill is added, renamed or removed, update this guide in the same change; `tests/test_skill_guide.py` checks that every skill is listed.
