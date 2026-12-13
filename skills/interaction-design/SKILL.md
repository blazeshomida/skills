---
name: interaction-design
description: Design or revise digital control behavior, navigation transitions, forms, dialogs, command palettes, wizards, gestures, feedback, focus and motion. Use for interaction contracts and state transitions rather than visual styling, product scope or generic code changes.
---

# Interaction design

Make each action discoverable, predictable and recoverable.

1. Identify the user's task, platform conventions, actual controls, input modes and existing behavior. Preserve familiar interaction patterns unless a material problem warrants changing them.
2. Model entry, idle, editing, pending, success, empty, error, disabled and exit states where relevant. Define events, transitions, guards, cancellation, back behavior and retained state. Distinguish focus, selection and activation.
3. Choose an established control pattern according to meaning, not appearance. Specify keyboard, pointer, touch and focus behavior; use [control contracts](references/controls.md) and the applicable accessibility guidance.
4. Make important actions visible and understandable. Gestures and shortcuts may supplement, not replace, discoverable accessible paths. Prevent duplicate or unintended consequential operations; support undo or recovery when possible.
5. Use motion to communicate state, continuity or feedback. Respect reduced-motion preferences and avoid delaying tasks for ornament.
6. Verify representative state transitions, focus, input modes, interruption, error recovery and supported devices. Report untested behavior; do not infer working interactions from a static mockup.

Use product-design for scope, visual-design for appearance, accessibility for requirements and web-ui for implementation. Prefer the actual platform's conventions rather than mechanically applying native patterns to the web.
