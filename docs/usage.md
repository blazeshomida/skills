# Use the skills

The catalog is a single source of reusable guidance. Select relevant skills for the task; do not load all 32 by default.

## Consumption modes

| Environment | Approach |
| --- | --- |
| Chat assistants with GitHub access | Read the relevant entrypoints and references at a reviewed revision. No native skill installation is necessary. |
| Codex / Claude Code with local filesystem access | Read the same source directly or install selected skills in a verified host discovery directory. |
| Offline or unsupported host | Use reviewed local resources when available, otherwise the consumer's essential local instructions; disclose missing guidance. |

For a consumer task, inspect its current revision and applicable AGENTS.md first. Use its approved Skills source revision; if none is recorded, identify a provisional reviewed revision. Fetch the relevant `skills/<name>/SKILL.md` and needed relative references or assets. Apply them to the actual task and project constraints. Reading through a connector is familiarization, not evidence of native activation or script execution. Do not request unnecessary credentials, installation or paid evaluation to read guidance.

When adopting the skills in a project, keep local commands, constraints, safety essentials and intentional exceptions in AGENTS.md. Do not resolve a conflict with existing project rules by silently imposing skill guidance.

## Catalog

Not sure which skill fits? The [reach-for-it-when guide](../skills/skill-picker/references/guide.md) gives each skill's moment in one line, with common pairings, for any assistant that can read this repository. In Claude Code, `/skill-picker` reads that guide and recommends one or two skills for the work you describe.

| Area | Skills |
| --- | --- |
| Meta | [skill-development](../skills/skill-development/SKILL.md), [skill-picker](../skills/skill-picker/SKILL.md) (user-invoked), [handoff](../skills/handoff/SKILL.md) (user-invoked) |
| Planning | [grilling](../skills/grilling/SKILL.md), [grill-with-docs](../skills/grill-with-docs/SKILL.md) (user-invoked), [linear-planning](../skills/linear-planning/SKILL.md) (user-invoked) |
| Engineering | [software-design](../skills/software-design/SKILL.md), [code-safety](../skills/code-safety/SKILL.md), [code-documentation](../skills/code-documentation/SKILL.md), [testing](../skills/testing/SKILL.md), [refactoring](../skills/refactoring/SKILL.md), [debugging](../skills/debugging/SKILL.md), [code-review](../skills/code-review/SKILL.md) |
| Languages | [javascript](../skills/javascript/SKILL.md), [typescript](../skills/typescript/SKILL.md), [python](../skills/python/SKILL.md), [rust](../skills/rust/SKILL.md) |
| Git and release | [git-commit](../skills/git-commit/SKILL.md), [git-worktree](../skills/git-worktree/SKILL.md), [pull-request](../skills/pull-request/SKILL.md), [release](../skills/release/SKILL.md) |
| Infrastructure | [project-setup](../skills/project-setup/SKILL.md), [dependency-management](../skills/dependency-management/SKILL.md), [ci-cd](../skills/ci-cd/SKILL.md) |
| Design | [digital-product-design](../skills/digital-product-design/SKILL.md), [product-design](../skills/product-design/SKILL.md), [visual-design](../skills/visual-design/SKILL.md), [interaction-design](../skills/interaction-design/SKILL.md), [accessibility](../skills/accessibility/SKILL.md), [web-ui](../skills/web-ui/SKILL.md), [design-review](../skills/design-review/SKILL.md), [data-visualization](../skills/data-visualization/SKILL.md) |

User-invoked skills set Claude Code's `disable-model-invocation: true`: Claude Code keeps their descriptions out of context and runs them only when started by name, such as `/linear-planning`. Other hosts may ignore the field; read the entrypoint directly there.

## Optional native installation

Use an established installer only when the host workflow benefits from one. Prefer project-local, pinned source revisions and a reviewed lockfile for reproducible installations. Inspect the host's actual discovery and scope rules, existing paths, local edits and duplicate skill names. Avoid global installation or overwrite without authorization.

The reviewed [Vercel Skills CLI v1.10.1](https://github.com/vercel-labs/skills/tree/v1.10.1) documents [private Git sources, full commit pins, installation and frozen restore](https://github.com/vercel-labs/skills/blob/v1.10.1/docs/commands.md), [host paths](https://github.com/vercel-labs/skills/blob/v1.10.1/docs/agents.md), and project lockfile content hashes. Its package manifest declares Node >=22.20.0. Verify package availability, identity, runtime and scripts before using a pinned installer; the actual registry lookup and execution were unavailable during research. Do not make Node a dependency of a Python or Rust project merely for skill access.

For example, after reviewing the installer and setting SKILLS_SHA to the approved full source commit, the following is a candidate pnpm workflow, not a tested installation:

```sh
pnpm dlx skills@1.10.1 add "blazeshomida/skills@${SKILLS_SHA}" --list
pnpm dlx skills@1.10.1 add "blazeshomida/skills@${SKILLS_SHA}" --agent codex --skill software-design code-safety testing
pnpm dlx skills@1.10.1 install --agent codex --frozen-lockfile --dry-run
```

Inspect the generated lock (source commit and hashes), installed contents and paths before committing or restoring. Restore without dry-run may overwrite locally modified installed files; inspect and preserve them first. The reviewed CLI lists Codex under `.agents/skills/` and Claude Code under `.claude/skills/`; verify actual host discovery, resource access and local scope. Do not infer discovery from directory creation alone. Use configured Git authentication, not embedded secrets. The [reviewed telemetry documentation](https://github.com/vercel-labs/skills/blob/v1.10.1/docs/troubleshooting.md#telemetry) states that disabling telemetry also disables security-audit requests; account for that loss of signal when using the documented opt-out.

Git-only alternative: from an authorized source checkout, verify the full source commit and export complete selected skill directories from that commit (not a potentially dirty worktree) into a fresh staging directory using Git archive. Review the exported files and copy into a verified destination only if it is absent; do not overwrite user files or follow untrusted symlinks. Keep the source commit and selected paths recorded. This alternative is optional and not a custom package manager.

## Claude Code plugin marketplace

The repository root is also a Claude Code marketplace (`.claude-plugin/marketplace.json`) with one plugin, `engineering-skills`, whose `source` is the repository root so that it serves `skills/` unchanged. The plugin manifest omits `version`, so Claude Code treats each commit as a new version; pin a revision by installing from a reviewed ref when reproducibility matters.

```sh
/plugin marketplace add blazeshomida/skills
/plugin install engineering-skills@blazeshomida-skills
/plugin marketplace update
```

Installing enables all skills in the plugin; the selection guidance above still applies. `scripts/validate_skills.py` checks that both manifests parse, names match and the source stays inside the repository. It is not host validation: run `claude plugin validate .` and confirm discovery in a real session before relying on it. This does not install anything into claude.ai; upload skills there individually.

## Acceptance and updates

Record the consumer revision, Skills source commit, selected guidance, mode and actual checks. Reference-mode acceptance verifies that the authorized connector can read the pinned entrypoints and required references. Native-mode acceptance additionally verifies installation/restoration and actual host discovery/resource loading where native use is required. Natural activation and execution quality remain separate behavioral evaluations; do not claim them based on source reading. Review source diffs before updating a pin and report missing checks.

No authenticated native install, frozen restore, host-discovery smoke test or paid agent evaluation has been performed for this guide. Native installation is not a prerequisite for reference-only use. See the [evaluation pilot](evaluations/README.md).
