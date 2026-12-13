# Scoped commit format

This is the proposed migrated convention, not the unmodified Conventional Commits specification or the entire upstream Gitmoji catalog. Honor existing repository rules and explicit exceptions until migration is approved.

## Grammar

```text
<tag>(<scope[,scope...]>): <gitmoji> <imperative title>
```

Require at least one meaningful scope for every tag. Use a logical module, feature, package or path; use `*` alone for genuinely repo-wide changes. Separate scopes with commas and no spaces. Use one primary Unicode Gitmoji, matching the tag; keep the title specific, present tense and without decorative trailing punctuation. Preserve exact package naming conventions, including scoped names where used. Do not force a parser's default grammar onto the project.

| Tag | Primary Gitmoji | Default change pressure |
| --- | --- | --- |
| BREAKING | 💥 | major |
| feat | ✨ | minor |
| fix | 🐛, 🔥 (legacy hotfix), 🔒 | patch |
| perf | ⚡ | patch |
| deprecation | 📝 | minor for stable public deprecation |
| docs | 📝 | patch |
| refactor | ♻️, 🚚, 🗑️ | patch |
| test | 🧪 | patch |
| style | 🎨, 🚨 | patch |
| chore | 🔧, 🔨, 👷, 📦, ⬆️, ⬇️, ➕, ➖, 📌, 🔀, ⏪, 🎉, 🦇 | patch, except release metadata or empty novelty history |

The table expresses project pressure if a release is made; it does not mandate publishing. Actual incompatible stable changes take precedence over lower-impact tags, including fixes or performance changes. Major-zero and prerelease policy is owned by release. The legacy mapping differs from upstream Gitmoji (for example, upstream uses 🚑 for hotfixes); preserve project mappings rather than silently switching. Deprecation now explicitly maps to 📝, resolving the legacy omission.

## Experimental scopes

Proposed disambiguation: `unstable/` prefixes an individual scope entry, not the entire comma-separated list. Use only for a documented non-stable surface. A bare `unstable` is insufficient to identify the affected target. Do not classify repo-wide work as unstable.

- `feat(unstable/parser): ✨ add draft streaming API` — patch pressure for the affected target only if no stable capability is affected.
- `BREAKING(unstable/core): 💥 rename experimental API` — incompatible draft API change, patch pressure if confined to that experimental surface.
- `feat(unstable/core,cli): ✨ expose import preview` — experimental core scope, stable CLI scope; stable feature pressure cannot be suppressed.
- `BREAKING(unstable/core,cli): 💥 change import contract` — stable CLI breaking pressure if its contract breaks; inspect real effect rather than inferring all target impacts from a title.

If a single title cannot accurately encode different stable effects, split coherent changes or record explicit per-target declarations in the project's authoritative mechanism. For a commit-driven parser unable to represent mixed impacts, require separable commits or conservative higher stable pressure and review; never infer a smaller bump from an ambiguous scope. Do not activate the proposed syntax in existing release automation without parser fixtures and an approved migration.

## Body and history

Use a body for substantive changes; omit when title fully explains a trivial change. Use bullet-only prose, each starting with one intent-matched Gitmoji and space. A body bullet may differ from the title's emoji. Explain meaningful effects, constraints and why; do not hide a breaking stable change in the body. Dependency versions, supported runtime versions and compatibility details are allowed when meaningful; reserve release-version announcements for authorized release automation.

```text
fix(parser): 🐛 preserve rejected rows

- 🐛 distinguish invalid input from an empty import
- 🧪 cover malformed rows and valid empty files
```

Keep required Git trailers or machine metadata when the repository, signing or contribution policy requires them; treat as explicit exceptions to bullet-only prose. Do not bypass hooks, signing or policy. Use a scoped, meaningful title for initial real content. Reserve `chore(meta): 🦇 BATMAN` for explicitly requested empty novelty pre-history commits, not meaningful initialization.

For projects using custom automation, reserve `chore(*): 🎉 release vX.Y.Z` for single-target version commits and `chore(*): 🎉 release` for multi-target version commits. Exclude such confirmed generated metadata commits from subsequent version pressure; do not exclude an ordinary implementation change merely because it uses a release-like title. Existing version tooling may require different generated titles; record that exception and migrate automation explicitly. No manual release commit or publish operation is authorized by this convention.

## Evidence

Legacy commit standard supplies the custom grammar and mapping. [Conventional Commits 1.0.0](https://www.conventionalcommits.org/en/v1.0.0/) supplies prior art for structured history but uses optional scopes and different breaking syntax. [Gitmoji](https://gitmoji.dev/) supplies scan-marker prior art; project mapping is deliberate. [Git commit documentation](https://git-scm.com/docs/git-commit) supplies index and commit semantics. [SemVer 2.0.0](https://semver.org/) establishes stable API deprecation impact. Consulted December 12, 2026. New required scope, per-entry unstable syntax, deprecation mapping and version-reference allowance are migration decisions, not claims of existing parser support.
