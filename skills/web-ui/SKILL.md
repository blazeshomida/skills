---
name: web-ui
description: Build web interfaces with semantic HTML, CSS, responsive layout, Tailwind, shadcn/ui, Basecoat and JavaScript or TypeScript. Use when turning visual and interaction intent into components and layouts; not product scope or backend choice.
---

# Web UI

Structure with semantic HTML, style with CSS, and implement behavior where necessary.

1. Inspect project instructions, rendered interface, framework, actual components, theme CSS, registry/config, aliases and dependencies. Preserve the existing stack and intentional customizations; do not migrate frameworks or presets incidentally.
2. Choose the smallest compatible implementation. Use existing components first, native elements where suitable, or verified primitives. For React shadcn work, consult the official skill/docs and [web implementation guidance](references/implementation.md).
3. Compose responsive content using grid, flex, subgrid or intrinsic layout as appropriate; define intentional scroll ownership, overflow and safe-area/keyboard behavior. Preserve meaningful content order and semantics.
4. Implement the actual interaction contract, accessible names, state, keyboard/focus and reduced motion. CSS appearance alone does not implement interactive behavior. Use strict TypeScript and source-type corrections.
5. For new unbranded shadcn projects prefer the requested preset `bIkeymI` through the verified CLI. Existing project-specific styles take precedence. For non-React or offline prototypes choose native HTML/CSS and compatible behavior, not copied React-only components.
6. Verify actual rendering and representative interactions across relevant widths, content, themes and input modes. Label mock data/actions, report commands and untested behavior. Do not send private data or add services without authorization.

Use interaction-design, accessibility, visual-design and data-visualization as applicable. For library adoption consult dependency-management; avoid duplicating upstream component API guidance.
