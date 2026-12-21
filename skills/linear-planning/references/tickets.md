# Tickets

Break a plan into tracer-bullet tickets, each declaring the tickets that block it.

## Draft slices

Look for prefactoring that makes the change easy, and put it first.

Make each ticket a **vertical slice**:

- It cuts a narrow but complete path through every layer the feature touches (schema, API, UI, tests), not one layer at a time.
- Once done, it is demoable or verifiable on its own.
- It fits a single fresh agent context.

Give each ticket its **blocking edges**: the tickets that must finish before it can start. A ticket that waits only on a decision, not on work, carries that decision as an open question instead of an invented blocker.

**Wide refactors are the exception.** A single mechanical change whose blast radius spans the codebase (renaming a column, retyping a shared symbol) cannot land green as one vertical slice. Sequence it as **expand–contract**:

1. **Expand**: add the new form beside the old, so nothing breaks.
2. **Migrate**: move call sites in batches sized by blast radius (per package or directory), each batch its own ticket blocked by the expand and green on its own.
3. **Contract**: remove the old form in a ticket blocked by every migrate batch.

When even the batches cannot stay green alone, keep the sequence on a shared integration branch and add a final integrate-and-verify ticket blocked by all of them; promise green only there.

## Review with the user

Present the breakdown as a numbered list. For each ticket give its title, what it delivers end to end, its blockers and its acceptance criteria. Ask whether:

- the granularity is right (too coarse or too fine);
- each blocker genuinely gates the ticket;
- any tickets should merge or split.

Iterate until the user approves the breakdown.

## Create the issues

1. Create the issues in dependency order, blockers first, so each blocker has an identifier.
2. Set the team and project resolved earlier. When the source is an existing issue, make each ticket its sub-issue. Leave labels, priority, estimate and assignee unset unless the user or project convention gives them.
3. Record each edge as a native Linear blocking relation, not as text.
4. Read the issues back and check titles, project, parent and every blocking relation. Fix any mismatch before reporting.

The frontier is every ticket whose blockers are done; report which tickets can start now.

## Issue template

Write the visible part for a person: short sentences in the glossary's terms. Put implementation detail for agents in the collapsible section at the end.

```markdown
## What to build

The end-to-end behavior this ticket makes work, from the user's point of view.

## Acceptance criteria

- [ ] <observable criterion>
- [ ] <observable criterion>

## Links

The spec, parent issue, ADRs or prototype this ticket comes from.

>>> Agent notes

Prefactoring, the modules and seams involved, test approach and risks.

>>>
```

Leave out file paths and code snippets, with the same prototype exception as the spec.
