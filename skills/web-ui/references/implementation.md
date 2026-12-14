# Web implementation and presets

## Choose a compatible path

Use actual project components, semantic HTML and CSS before adding dependencies. For React, shadcn/ui provides source components with library-specific behavior and CSS/Tailwind composition; inspect the actual primitive base, registry and customized files. Use the [official shadcn skill](https://ui.shadcn.com/docs/skills) or the installed-version documentation for component APIs and generation. Do not assume Base UI and Radix component signatures are interchangeable. Preview changes with supported CLI dry-run/diff commands where available; preserve local edits and aliases. Review generated code and CSS before applying.

For non-React sites, [Basecoat](https://basecoatui.com/introduction/) provides shadcn-inspired styling and vanilla JavaScript for some interactive components. Use its actual documented component contracts or native HTML and suitable behavior; do not assume copying CSS yields an accessible interactive control. For offline prototypes, bundle permitted assets locally, use representative content and only implement requested behavior. Label mock data and unsupported actions. Do not introduce a CDN runtime or upload data when self-contained/local-only operation is required.

## Preferred preset and existing projects

For new unbranded shadcn projects, the user-supplied case-sensitive preset is `bIkeymI`. Do not interpret opaque codes by hand or invent decoded values. The official CLI documents a read-only `preset decode` operation; use a trusted, compatible, explicitly selected installed CLI version to inspect it when available. Then generate or preview the chosen configuration in a disposable authorized project and verify actual tokens and components. Do not execute an unreviewed latest package merely to decode a preset.

Existing project configuration remains authoritative:

- The React starter at 43b7c28 documents applying `bIkeymI` with shadcn 4.24.1. Its actual components.json and stylesheet declare Base Vega, neutral, Lucide and Inter Variable, with RTL retained. This supersedes the earlier Luma/zinc/Tabler observation; it is evidence for the recorded generated configuration, not a guarantee about future CLI versions.
- an application at d2685e7 documents its distinct `b1YmpVh4c` preset. Actual components.json and stylesheet declare Base Nova, neutral, Lucide and Inter Variable, with project-specific semantic marks and customized controls. Preserve this application-specific design and client-local data boundaries; do not introduce Start, Nitro, backend or auth incidentally.
- Use the preferred preset for compatible new work, not as an instruction to overwrite either existing theme. Inspect actual generated files, project instructions and installed CLI support. The current review read the landed files and recorded preset provenance; it did not regenerate a preset or run new browser checks.

Neutral-first is a visual-design preference, not a requirement to remove semantic colors, change icons or override a brand. Use project tokens; theme editors such as tweakcn are optional tools for exploration, not conformance validators.

## Layout and verification

Use semantic document order and content-driven wrapping. Choose CSS layout primitives for available space, including subgrid for alignment across nested repeated cells where supported. Avoid absolute-positioned screenshot replicas, fixed widths that truncate content, and global overflow hiding that masks clipping. For app shells, deliberate scroll regions should remain usable with keyboard, zoom, soft keyboard and safe areas. Essential data tables or charts may require two-dimensional scrolling; preserve readable alternatives and access to controls.

Use actual component state and accessible interaction patterns. Verify client/server boundaries and local data requirements; an imported file should not leave the client if the product promises local-only processing. Check narrow/wide rendering, long content, empty/loading/error states, keyboard, touch, focus and reduced motion. Distinguish static render, functional interaction, tests and deployed verification.

## Sources

[Ethan Marcotte, Responsive Web Design](https://alistapart.com/article/responsive-web-design/) motivates adaptation rather than fixed canvas; [Every Layout rudiments](https://every-layout.dev/rudiments/) by Heydon Pickering and Andy Bell provides content-driven composition prior art. [shadcn theming](https://ui.shadcn.com/docs/theming), [preset commands](https://ui.shadcn.com/docs/changelog/2026-04-preset-commands), [official skills](https://ui.shadcn.com/docs/skills), [Basecoat introduction](https://basecoatui.com/introduction/) and [APG keyboard interface](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/) support implementation choices. Rechecked December 13, 2026. Actual browser/library support and upstream CLI versions still require verification in the target project.
