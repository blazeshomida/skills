# Safe structural transformations

## Choose the transformation by the problem

| Problem | Candidate approach | Check |
| --- | --- | --- |
| Confusing expressions or names | Clarify domain vocabulary; extract a meaningful expression if helpful | Same units, evaluation order and side effects. |
| Mixed responsibilities | Separate decisions that change independently | No new cycles or scattered invariants. |
| Related behavior scattered or crowded with unrelated files | Group within the owning module, recursively only where useful | Preserve imports, behavior, test discovery and framework constraints. |
| Consumers reach into another module's private implementation | Route through an intentional interface or move genuinely shared policy to its appropriate owner | Preserve supported public paths; avoid cycles, accidental exports and new shared dumping grounds. |
| Repeated meaningful policy | Consolidate at its actual owner | Same semantics, not just similar syntax. |
| Hard-to-test legacy dependency | Introduce a narrow seam at a meaningful boundary | Preserve real behavior and production defaults. |
| Feature difficult to add | Make preparatory structural changes first | Existing behavior remains green before feature. |
| Bloated or speculative abstraction | Inline or simplify unnecessary indirection | Maintain required extension and compatibility points. |

Use software-design for ownership and module-boundary decisions; trace actual consumers before moves and check the resulting dependency map. Avoid automatic rule-of-three extraction, mandatory layers and arbitrary length targets. Evaluate coupling, locality of change and reader obligations. Do not move complexity from a consumer into an unmaintainable helper. Preserve existing supported entry points and use explicit migrations for authorized breaks.

## Legacy code

Observe current behavior through stable boundaries before changing internals. Label characterization tests as observations rather than specifications. If current behavior contradicts requirements, document the discrepancy and handle the correction as a separate behavior change. Use an existing seam or introduce the smallest necessary one; avoid pervasive dependency injection just to obtain isolated tests.

For an import pipeline, first capture valid rows, rejection results, output order and partial writes. Move parsing into a cohesive module while keeping public calls and observed effects unchanged. Verify the same fixtures before and after. A changed retry policy, ordering or failure guarantee needs its own explicit contract and tests.

Keep steps reversible. Preserve developer work and avoid broad formatting or generated-file edits. Change the authoritative generator when applicable. For performance work, define representative measurements; no speed claim from structural appearance alone.

## Research basis

Accessed December 12, 2026.

- [Fowler, Definition of Refactoring](https://martinfowler.com/bliki/DefinitionOfRefactoring.html): behavior preservation distinguishes a structural transformation from a feature or fix.
- [Fowler, An example of preparatory refactoring](https://martinfowler.com/articles/preparatory-refactoring-example.html): concrete example of Beck's strategy of making a desired change easier before adding it. Not permission for unrelated cleanup.
- [Feathers, Looking Back at Working Effectively with Legacy Code](https://www.infoq.com/podcasts/working-effectively-legacy-code/): characterization and seams provide safety around legacy behavior. Interview, not the entire book.
- [Fowler, Legacy Seam](https://martinfowler.com/bliki/LegacySeam.html): seams allow controlled variation at boundaries; adapt to existing architecture.

These are scoped practitioner methods. No universal transformation sequence guarantees equivalent behavior.
