---
name: software-design
description: Design or review software architecture, module boundaries, public APIs, domain models and glossaries, architecture decision records, semantic naming, cohesion, coupling, and abstractions. Use for meaningful structural changes, developer-facing interface usability, API naming or responsibility decisions, not routine syntax edits, visual design, or general formatting.
---

# Software design

Design software as a product for its consumers and maintainers. Optimize for understandable use and change, not the number of modules or patterns.

## Workflow

1. Identify the domain, actual change request, public contracts, consumers, ownership, and constraints. Read exports, dependencies, tests, and nearby implementations before proposing a structure.
2. Investigate existing solutions for consequential design decisions: inspect project and ecosystem capabilities, then exact or analogous approaches across languages and domains where useful. Use [design guidance](references/design.md) to assess what transfers, whether to reuse or adapt, and why a new solution is justified. Identify decisions likely to change together and knowledge that leaks across boundaries. Compare at least the existing structure and a simpler plausible alternative.
3. Prefer cohesive, recursively organized modules when responsibilities change together. Keep implementation, associated types and focused tests near their owner where practical. Use the narrowest appropriate common owner for genuinely shared behavior; assess coupling and dependency direction separately from directory layout.
4. Define the smallest useful public surface. For consequential developer-facing interfaces, sketch representative calling code before implementation, including common use, genuine advanced needs and likely misuse. Use [developer-experience guidance](references/developer-experience.md) to evaluate discoverability, feedback and consumer friction without weakening correctness or compatibility. Cross module boundaries through supported interfaces rather than private implementation paths. Keep internal representations private; make caller-visible behavior, units, absence, mutation, I/O and cost explicit.
5. Use [naming guidance](references/naming.md) for domain vocabulary and API decisions. When a project keeps or needs a glossary or decision records, use [domain model guidance](references/domain-model.md). Use [design guidance](references/design.md) for decomposition and abstraction tradeoffs.
6. Preserve existing supported behavior unless an authorized contract change is intended. Prefer small behavior-preserving steps with focused tests. Do not introduce a shared abstraction solely because two sites look alike.
7. Review against concrete scenarios: where does a change land, what else must change, what can callers misuse, what behavior is exposed, can consumers discover and correctly use the interface, can a fresh contributor or agent locate ownership and verify a focused change without unrelated context, and how will it be verified?

## Boundaries

This skill owns shared architecture and naming judgment. For type-system bypasses, invariants and untrusted inputs, consult the available code-safety skill or applicable project safety policy. For how to express guarantees in documentation, consult code-documentation or project documentation guidance. Language-specific casing and syntax remain with language conventions. Do not require sibling skills to be installed to use this skill.

Report choices, alternatives, affected public boundaries, compatibility risks and verification. Prefer targeted improvements over speculative rewrites.
