# Spec

Write down what the conversation and the codebase already settled, in the project's own vocabulary.

## Steps

1. Sketch the test seams: the points where tests will observe the feature. Prefer existing seams and the highest one that works; fewer seams are better. Confirm them with the user, with a line on what each seam catches and misses. The testing skill covers seam choice in depth.
2. Draft the spec with the template below. Mark each decision as **accepted** (name who settled it, or the ADR) or **proposed**.
3. Show the draft to the user and revise until they approve it.
4. Publish it where the project keeps specs. Without a convention, create a Linear document in the project; when the spec covers one feature inside a larger project, a parent issue whose sub-issues become the tickets also works. Link related research, decisions and pull requests instead of copying them.

Leave out file paths and code snippets; they go stale. One exception: a prototype snippet that states a decision more precisely than prose (a state machine, schema or type shape), trimmed to the decision and labelled as coming from the prototype.

## Template

```markdown
## Problem

The problem from the user's point of view.

## Solution

The solution from the user's point of view.

## User stories

1. As a <actor>, I want <capability>, so that <benefit>.

(Numbered, covering every behavior in scope.)

## Implementation decisions

- <decision> (accepted: <source> | proposed)

Modules built or changed, their interfaces, schema and API contracts, and architectural choices.

## Testing decisions

The agreed seams, which modules they cover, what a good test observes (external behavior only) and prior art in the codebase.

## Out of scope

## Open questions

## Links

Source conversation or issue, ADRs, research and related work.
```
