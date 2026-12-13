# Visual system

## Design from content

Choose a type hierarchy and spacing rhythm from the actual content and screen density. Use meaningful text roles and readable line length/height; test headings, paragraphs, truncated labels and long translations. Align comparable metrics and use tabular numerals where they improve scanning. Avoid shrinking important content simply to fit a fixed screenshot.

Begin with neutral surfaces and typography when brand is unspecified, using contrast, grouping and alignment to test hierarchy before selecting accents. Preserve meaningful status and data colors, with text, symbols, labels or other redundant cues. Color intensity should reflect importance or data meaning rather than decoration. Do not impose neutrality on an established branded product or color-critical visualization.

Define tokens by function: background/foreground, surface, muted, border, input, focus, accent, primary, destructive, status and chart roles. Pair foreground/background values; inspect compositing, transparency, interactive states and supported light/dark themes. A neutral token is not automatically accessible. Use the accessibility skill for measured contrast criteria. A theme editor such as tweakcn can help explore variations; review resulting CSS and rendered contrast before adoption. Its site content was not readable during this recheck, so do not infer exact current features.

Compose primitive controls into patterns and full screens; evaluate component variants in context with representative content. Borrow the useful component-to-page perspective from Atomic Design without mandating its naming taxonomy or extracting every similar UI. Match the established icon family, radius and density; icon-only controls require meaningful accessible names.

## Project preference

The user prefers shadcn-style neutral-first composition, with brand and chart colors adjustable per product. The preferred case-sensitive preset code is `bIkeymI`. Keep preset application and version-dependent details with web-ui; do not guess its decoded configuration. Existing project tokens and brand requirements override the new-project preference.

## Research basis

[Nielsen Norman Group, Principles of Visual Design](https://www.nngroup.com/articles/principles-visual-design/) supports hierarchy, contrast, balance and grouping. [Brad Frost, Atomic Design methodology](https://atomicdesign.bradfrost.com/chapter-2/) supports evaluating component systems at page level. [Refactoring UI](https://refactoringui.com/) by Adam Wathan and Steve Schoger supplies practical visual-design prior art; public examples/overview consulted, not the full paid book. Ellen Lupton's *Thinking with Type* remains further reading, not a claim of particular rules from an unread text. [shadcn theming](https://ui.shadcn.com/docs/theming) illustrates semantic color pairs. Neutral-first and the specific preset are user preferences; the density and decoration guidance is a contextual synthesis. Sources rechecked December 13, 2026.
