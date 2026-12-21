# Review and integration

## Size and description

Commit granularity and PR granularity are independent. Prefer a cohesive workstream PR with logically meaningful commits and intermediate focused verification. Split when concerns are genuinely independent, a dependency requires review order, release schedules differ, risk changes materially, or the combined diff becomes difficult to review. Do not create one PR per trivial edit or repeated paid-agent verification cycle.

Use the repository's commit title grammar for PR titles where configured. Describe the combined effect, not a list of commits. Under the migrated custom convention, a stable breaking change must be visible in the title even if supporting commits have lower-impact tags. Do not put release intent in ordinary PR titles.

Keep a short result-oriented summary and concrete change bullets; explain what matters to consumers and maintainers. Include exact check commands, reviewed revision, actual outcomes and missing evidence. Include current screenshots, short recordings, CLI output or before/after examples for behavior that is difficult to evaluate from prose. Redact sensitive data. Use alerts for consequential compatibility or rollout concerns; tables, task lists and details blocks only when helpful. Link related issues or decisions for context; use closing keywords only when the issue is fully resolved.

State merge risk in two parts. The **door** is two-way when the change can be reverted cheaply and one-way when it is destructive or hard to reverse, such as a data migration, a deleted resource, a published contract or a release. The **blast radius** names what a wrong change would affect, such as consumers, data, layout or deployments. When a structural change is hard to follow in prose, add the smallest visual that makes the point: pseudocode, a call tree, a file tree, a diff sketch or a Mermaid diagram.

Required incomplete work is a blocker, not a follow-up. Omit empty sections. Update the description when material scope or verification changes. Preserve the distinction between draft, ready for review, and ready to merge.

## Merge gate

- Confirm user authorization and the current target/head, intended diff and relevant review decisions. If the head changed materially, reverify; use an expected-head precondition where the integration tool supports it.
- Verify required checks against the correct revision, including actual execution rather than a badge or queued workflow. Do not equate a cancelled, skipped, empty or billing-blocked job with passing tests. Independent local evidence may be accepted only when the project's requirements permit it; an explanation alone is not a waiver of protections.
- Confirm required reviews, migration work, visual evidence and material findings are resolved or expressly accepted under project policy. Do not bypass branch rules or approve on behalf of an unauthorized reviewer.
- Prefer GitHub rebase and merge for this collection's linear-history projects, preserving meaningful individual commits. Use squash only when the owner explicitly chooses it; do not fall back to merge commits when rebase is blocked. Respect repository-specific policy elsewhere.
- If conflicts, changed refs, unavailable verification or protection rules prevent authorized integration, report the blocker. Do not force-push the default branch or fabricate success.

After integration verify PR status, intended base and landed changes. GitHub rebase and merge creates new commit IDs; original head ancestry alone is not a reliable test. Compare the actual landed range or affected files and account for subsequent main changes. Confirm whether branch cleanup was requested separately and consult git-worktree if available. Do not delete branches with new unmerged commits or dependent PRs.

## Evidence

Consulted December 12, 2026: [GitHub pull request merges](https://docs.github.com/en/pull-requests/reference/pull-request-merges) explains merge strategies and rewritten GitHub rebase SHAs. Legacy PR standard and template supply the project format, visual evidence and linear-history preference. [Matt Pocock's pr skill](https://github.com/mattpocock/skills/tree/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/engineering/pr) (MIT, commit 6634aff, accessed December 21, 2026; [upstream license](../LICENSE-mattpocock-skills.txt)) supplies the door and blast-radius note and the smallest-visual summary; it credits that visual menu to Dex Horthy's show-me skill. Workstream batching and proportionate verification are project decisions; actual gates and permissions remain repository-specific.
