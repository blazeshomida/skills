# Design workflow and routing

| Question | Skill owner |
| --- | --- |
| Which problems, users, features and destinations matter? | product-design |
| How should information and components look? | visual-design |
| How should actions, controls, gestures and state transitions work? | interaction-design |
| Can people perceive, understand and operate the interface? | accessibility |
| How should HTML, CSS and component behavior be implemented? | web-ui |
| Which visualization faithfully answers a data question? | data-visualization |
| Does the design or implementation achieve the intended outcome? | design-review |
| How should a developer-facing API or internal software boundary work? | software-design |

The coordinating skill is useful when these decisions span disciplines. A single dialog fix or typography change does not require a complete product-design process. Respect existing brand, platform and system constraints before introducing a visual direction. Use neutral-first composition as a preference for unbranded work, not a universal mandate.

For substantial work, frame the outcome and uncertainty, explore existing products and comparable systems, narrow a problem, compare solutions, prototype the consequential path, then evaluate with suitable evidence. Continue iterating as discoveries change assumptions. Specify whether deliverables are a brief, flow, screen model, static prototype, working implementation or review.

Example: a prop-account manager may need account status and payout eligibility before a journal or market-data tool. First establish data ownership and account lifecycle; then design navigation and states, choose chart encodings only for useful questions, implement only approved scope, and evaluate against account-management tasks. Do not automatically add brokerage integration, backend services or simulated account access.

## Research basis

[Design Council Double Diamond](https://www.designcouncil.org.uk/resources/the-double-diamond/) supports exploration and narrowing of problems and solutions. [GOV.UK user research](https://www.gov.uk/service-manual/user-research) provides discovery and evaluation methods. [Don Norman, Affordances and Design](https://jnd.org/affordances-and-design/) motivates understandable perceived actions and conventions. Jesse James Garrett's *The Elements of User Experience* is further reading on layers of experience; the earlier draft consulted the publisher overview, not the full book. Methods are adapted here, not a mandatory sequence or evidence of user research. Sources rechecked December 13, 2026.
