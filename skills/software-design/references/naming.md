# Semantic naming

Choose names by contract and domain meaning, not a universal list of preferred words. Preserve external API compatibility when intentional and document differences. Use target-language spelling and casing.

| Role | Default form | Examples (illustrative) |
| --- | --- | --- |
| Entity or value | Noun | Account, Price |
| Collection | Plural or collective noun | orders, Ledger |
| Operation | Verb or verb phrase | submit, settle |
| Measurement | Established noun or symbol | variance, drawdown |
| Predicate | Condition or question | is_empty, can_withdraw |
| Event | Completed occurrence | OrderFilled |
| State | Condition or participle | ACTIVE, EXPIRED |
| Performing component | Agent noun where meaningful | Parser, Estimator |

These are semantic defaults, not a requirement to create classes or start every callable with a verb. Keep conventional mathematical notation when familiar to readers; define unfamiliar symbols.

| Operation | Meaning when consistent with domain |
| --- | --- |
| get / find | Retrieve existing value / search for match; state absence semantics. |
| parse / validate | Interpret representation / check against contract. |
| resolve | Determine applicable definition or value from context. |
| calculate / estimate | Compute a quantity / infer under assumptions. |
| assess / select | Determine satisfaction of criteria / choose among alternatives. |
| record / apply | Preserve observation / carry out effect or transition. |
| reconcile | Compare and establish agreement between records. |

- Use concise names when a namespace supplies context; qualify real differences in units, scope, ownership, timing, basis or behavior.
- Distinguish occurrence, availability, observation, recording and effective time; distinguish actual, estimated, hypothetical and reconciled values.
- Distinguish request, acceptance, completion and current state. An eligibility predicate does not authorize an action; recording an event does not change the external system.
- Prefer positive predicates where practical. Singular for individuals and plural/collective for collections. Avoid vague suffixes such as Manager, Handler, Helper or Util unless they convey a specific role.
- Make expensive conversion, I/O, mutation, allocation or failure clear through the name, signature, or documentation. Do not impose Rust ownership or accessor spelling on JavaScript or Python.

Source: [Rust API naming guidelines](https://rust-lang.github.io/api-guidelines/naming.html) (accessed December 12, 2026): names distinguish accessor/conversion costs and ownership in Rust. Generalize caller expectations, not Rust-specific prefixes. Legacy naming standard is the source of the project vocabulary recorded here.
