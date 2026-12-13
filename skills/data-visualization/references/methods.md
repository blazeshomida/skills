# Visualization methods

## Start with task and data

Adapt Munzner's nested model: verify the domain problem and data, abstract the necessary comparisons, select encoding/interaction, then implement efficiently. A technically correct chart may still answer the wrong question. Evaluate each level separately.

| User task | Useful starting point |
| --- | --- |
| Compare category magnitudes | Ordered bars or aligned dots on a common scale. |
| Read exact individual values | Table with meaningful units and sortable comparisons where useful. |
| Follow change over time | Line or step chart appropriate to sampling and state semantics. |
| Inspect a distribution | Histogram, ECDF, box/quantile summaries or individual points according to the question. |
| Compare relationships | Scatterplot; handle overplotting and distinguish association from causation. |
| Compare uncertainty | Clearly explained intervals, bands or distributions with the relevant estimate and method. |
| Compare part-to-whole | Bars or stacked bars with clear denominators; use a pie only when broad shares and few categories fit the task. |

Prefer aligned positions and lengths for precise quantitative comparison over area, angle or hue where feasible; the research supports task-dependent perceptual advantages, not an absolute chart ranking. Use direct labels where possible, preserve consistent scale for comparable panels and avoid arbitrary dual axes. A bar's length encoding normally needs a zero baseline; a line can use a justified nonzero domain with visible scale. For logarithmic scales, label clearly and check valid positive values. Avoid 3D decoration that distorts magnitude.

Use sequential palettes for ordered values, diverging palettes for meaningful midpoints, and categorical colors for distinct groups. Do not rely on hue alone. Use consistent semantic mappings, direct labels, patterns or markers as useful. Preserve legends, tooltips and keyboard or non-pointer access where necessary; supply text/table alternatives for meaningful information. A chart is not accessible merely because its theme passes one contrast test.

## Verify the visualization

Check computed values against the source; distinguish zero, missing, unavailable and filtered data. Document transformations, units, aggregation and scale. Test edge cases such as empty data, extreme values, unequal groups, overlapping marks, time discontinuities and narrow layouts. Tooltips must match plotted values, and filtering must not silently redefine the population. Validate both representation and interpretation; do not add decorative charts merely to fill dashboard space.

## Research basis

[Tamara Munzner, A Nested Model for Visualization Design and Validation (2009)](https://doi.org/10.1109/TVCG.2009.111) supports distinct validation layers; the indexed abstract was consulted, not the full paper. [Cleveland and McGill, Graphical Perception (1987)](https://doi.org/10.2307/2981473) and [An experiment in graphical perception](https://www.sciencedirect.com/science/article/pii/S0020737386800190) provide research context on perceptual judgments; available indexed summaries were consulted rather than full studies. Chart suggestions are practical adaptations, not universal empirical rankings. [WCAG 2.2](https://www.w3.org/TR/WCAG22/) supports applicable non-color, contrast and text-alternative requirements. Rechecked December 13, 2026.
