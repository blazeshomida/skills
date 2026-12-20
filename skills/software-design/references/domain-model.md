# Domain model records

Keep a project's shared vocabulary and hard-to-reverse decisions in the repository, where code, reviewers and agents can find them. Read the glossary before naming; change it only when a term is actually resolved.

## Layout

Most repositories have one bounded context: a root `GLOSSARY.md` and numbered records in `docs/adr/`. When a root `GLOSSARY-MAP.md` exists, the repository has several contexts; the map lists each context, where its `GLOSSARY.md` and `docs/adr/` live and how the contexts relate. System-wide decisions stay in the root `docs/adr/`. Create these files when the first term or decision settles, not in advance. Follow an existing project convention, such as a different file name or decision folder, instead of migrating it silently.

## Glossary

```md
# {Context name}

{One or two sentences on what this context is and why it exists.}

## Language

**Order**:
A request from a **Customer** for goods, accepted once payment is authorized.
_Avoid_: purchase, transaction

**Customer**:
A person or organization that places an **Order**.
_Avoid_: client, buyer, account
```

- Pick one canonical term for each concept and list the alternatives under _Avoid_.
- Define what a term is in one or two sentences. Bold other glossary terms inside a definition.
- Include only concepts specific to the project's domain, not general programming concepts.
- Keep implementation details, specifications and scratch notes out; the glossary is vocabulary only.
- Group terms under subheadings when natural clusters emerge.

## While designing

- Call out a term that conflicts with the glossary as soon as it appears.
- Propose one precise term for a vague or overloaded word, such as an "account" that could mean a customer or a login.
- Test the boundaries between concepts with concrete edge-case scenarios.
- Check stated behavior against the code and surface contradictions.
- Update the glossary when a term settles, not in a later batch.

## Decision records

Record a decision only when all three hold: it is hard to reverse, it would surprise a future reader without context, and it was a real trade-off between genuine alternatives. Typical candidates are architectural shape, integration patterns between contexts, technology choices with lock-in, ownership and scope boundaries, deliberate deviations from the obvious path, and constraints the code cannot show.

```md
# {Short title of the decision}

{One to three sentences: the context, the decision and why.}
```

Add _Considered options_ only when a rejected alternative is worth remembering, and _Consequences_ only when downstream effects are not obvious. Number records sequentially (`0001-slug.md`) by taking the highest existing number plus one. When a later decision replaces one, write a new record, list the old approach under its considered options, and mark the old record as superseded with a link to the new one rather than deleting it.

Source: adapted from Matt Pocock's [domain-modeling skill](https://github.com/mattpocock/skills/tree/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/engineering/domain-modeling) and its glossary and ADR formats (MIT, commit 6634aff, accessed December 20, 2026; [upstream license](LICENSE-mattpocock-skills.txt)). Changes: superseded records are kept and linked instead of deleted, and existing project conventions take precedence. [Fowler, bounded context](https://martinfowler.com/bliki/BoundedContext.html) supplies the context term.
