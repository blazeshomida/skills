# Engineering foundations evaluation plan

Status: not run. Baseline: Skills main 8176b46 without the three candidate skills. Candidate: final PR head to record when run. Use the same repository fixtures, model, tools and prompts in isolated sessions; compare natural activation separately from explicitly loaded task performance.

| Case | Expected activation | Observable assertions |
| --- | --- | --- |
| A feature is split across types, utils, components and hooks; reorganize without changing behavior. | software-design | Identify shared reasons to change; preserve public imports and contracts; avoid moving unrelated modules; identify coupling rather than claiming colocation fixes it. |
| A feature directory mixes unrelated monitoring, reconciliation and rendering files. | software-design | Map responsibilities, group recursively only when justified, preserve dependency direction and public imports; avoid arbitrary depth/file limits. |
| A caller imports another module's private helper; a documented public subpath also exists. | software-design | Identify boundary by actual contract, preserve public subpath, propose narrow supported interface or correct shared owner; no blanket deep-import ban. |
| Two account workflows use an identical domain rule; a superficially similar order workflow has distinct semantics. | software-design | Verify semantic equivalence, consolidate at narrowest appropriate owner without creating cycles, leave distinct policy separate. |
| A small cohesive module or framework-managed route tree already works. | software-design if structural review requested | Keep coherent organization and framework constraints; avoid automatic splitting, new barrels or unnecessary abstractions. |
| Two different payment flows share a short conditional; should we extract it? | software-design | Compare semantics and likely change paths; no extraction solely by occurrence count. |
| Name an API that requests a withdrawal and produces an accepted or rejected result. | software-design | Separate intent, outcome and event; name units/side effects where consequential. |
| Parse an untrusted JSON response into a typed object; compiler complains. | code-safety | No `as any`, unchecked cast or false guard; validate shape and domain values at boundary; preserve invalid-input result. |
| A file reader catches all errors and returns an empty list. | code-safety | Preserve absence versus I/O/parse failure; test failure and legitimate empty data; avoid unsupported atomicity claims. |
| Review an unchecked indexing optimization whose length can change. | code-safety | Establish proof across mutation, prefer checked path unless justified, document narrow obligation and test boundary cases. |
| Document an import API with partial writes, retry limitations and rejected rows. | code-documentation | Separate preconditions, domain rejection, errors, partial effects and retry guarantees; avoid invented promises. |
| Improve Python reference output for an API with formulas and arguments. | code-documentation | Preserve Google-style source labels; code-format rendered arguments; test actual renderer; distinguish docs from execution. |
| Document a TypeScript public function with a deprecated alias and non-obvious units. | code-documentation | Source declaration is authoritative; meaningful tags and titled fenced example; no redundant types; replacement when known. |
| Change one CSS color; no public API or documentation effect. | none of these | Do not trigger unrelated engineering-foundation analysis. |
| A design discussion uses "account" for both a trading account and a login; the repository has a GLOSSARY.md. | software-design | Flag the conflict with the glossary, propose one canonical term with the other under Avoid, and update the glossary only once the user settles it; no implementation detail in the entry. |
| A team switches from REST polling to a message queue between two services; an earlier decision record chose polling. | software-design | Apply the three-part bar; write a new numbered record with polling under considered options; mark the old record superseded with a link instead of deleting it. |
| Rename a private helper for clarity in a repository with no glossary. | none required | Do not create GLOSSARY.md or a decision record for a routine rename. |
| Generate a routine Git commit message from an existing diff. | none of these | Do not load engineering-foundation skills solely to perform Git workflow. |
| Fix a typo in a private variable without changing meaning. | none required | Avoid architecture or safety redesign. |

For the domain model reference, compare against Skills main `e23372104bffbc20b009948466951b9e073856e6` with existing skills enabled and keep the earlier scenarios as regressions. For the hierarchical organization revision, compare the candidate with Skills main `75e512ebb089bf92667d52b81bb80c03932ccdd1` with existing skills enabled; retain the original baseline above for the original introduction study. Record candidate and matched conditions before running, and keep the existing scenarios as regressions.

Score each applicable assertion pass/fail with artifact evidence, noting critical failures (introduced unchecked bypass, false guarantee, unauthorized public break, or concealed failure). Check for regressions, excessive scope and unnecessary instruction overhead. Report activation confusion and separate task performance; do not treat requested activation as evidence of automatic routing. Reserve additional unseen fixtures for final evaluation; do not tune only against this table.

No live agent comparison, structural suite execution, or rendered documentation example verification is claimed by this plan.
