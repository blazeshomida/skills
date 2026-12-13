---
name: accessibility
description: Design, implement, audit or remediate accessible digital interfaces, including WCAG 2.2, semantic HTML, keyboard navigation, focus, contrast, assistive technology, touch targets, reflow and reduced motion. Use when accessibility requirements or barriers are material; not as a claim that a component library guarantees compliance.
---

# Accessibility

Treat accessibility as a requirement of the complete task, not a final visual polish pass.

1. Identify platform, content, supported input/assistive technologies, scope and applicable requirements. For web, target WCAG 2.2 Level AA by default unless applicable requirements demand otherwise. Native platforms need their own relevant guidance.
2. Use semantic native elements where suitable; verify accessible names, roles, values, labels, relationships, state announcements and keyboard behavior. Consult the exact APG pattern for custom widgets.
3. Verify perceivable content, meaningful contrast, non-color cues, text alternatives, zoom/reflow, pointer access, focus visibility and order, errors and recovery. Use [web verification](references/web-checks.md) for criteria and exceptions.
4. Prefer accessible alternatives to drag, gesture, hover-only or motion-dependent access. Preserve functionality across input methods and respect user settings; test consequential multi-step workflows.
5. Use applicable automated checks and manual keyboard, contrast, zoom, touch and assistive technology checks. Include users with disabilities where appropriate and feasible. Distinguish actual failures from risks and untested states.
6. Report criteria, scope, methods, environment, findings and remaining gaps. Never claim full conformance from a screenshot, design system, automated scan or limited component check.

Use interaction-design for control contracts, visual-design for tokens and web-ui for implementation. If tools or assistive technologies are unavailable, disclose the gap and do not fabricate verification.
