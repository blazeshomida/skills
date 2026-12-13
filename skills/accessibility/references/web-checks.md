# Web accessibility verification

Use the normative [WCAG 2.2 Recommendation](https://www.w3.org/TR/WCAG22/) and relevant Understanding documents for full criteria, definitions, exceptions and conformance scope. This is a practical starting checklist, not a complete compliance audit.

| Criterion | Check |
| --- | --- |
| 1.1.1 Non-text Content (A) | Provide appropriate equivalents; decorative content should not create unnecessary announcements. |
| 1.3.1 Info and Relationships (A) | Programmatic structure, labels and relationships match meaning. |
| 1.4.1 Use of Color (A) | Meaning is not conveyed by color alone. |
| 1.4.3 Contrast (AA) | Text contrast 4.5:1; qualifying large text 3:1; check applicable exceptions. |
| 1.4.4 Resize Text (AA) | Text can resize to 200% without losing content/functionality, subject to criterion exceptions. |
| 1.4.10 Reflow (AA) | Vertical content at equivalent 320 CSS px width, horizontal content at equivalent 256 CSS px height; exception for necessary two-dimensional layout. |
| 1.4.11 Non-text Contrast (AA) | Required visual information for UI components/states and graphical objects generally needs 3:1 against adjacent colors, with criterion exceptions. |
| 2.1.1 / 2.1.2 Keyboard / No Keyboard Trap (A) | Keyboard-operable functions and escape from focus regions, subject to criterion scope. |
| 2.4.3 / 2.4.7 / 2.4.11 (A/AA) | Meaningful focus order, visible keyboard focus and focused component not entirely hidden by author-created content. |
| 2.5.1 / 2.5.7 (A/AA) | Single-pointer alternatives to path/multipoint gestures or dragging where required; respect essential exceptions. |
| 2.5.8 Target Size Minimum (AA) | 24 by 24 CSS px or an applicable exception (spacing, equivalent, inline, user-agent control, essential). |
| 3.3.1 / 3.3.2 / 3.3.3 (A/AA) | Identify errors, provide labels/instructions and suggestions where applicable. |
| 3.3.4 Error Prevention (AA) | For covered legal/financial/data submissions, provide required reversal, checking or review mechanisms. |
| 4.1.2 / 4.1.3 (A/AA) | Accessible name, role, value; programmatically determinable status messages without unnecessary focus changes. |

Larger targets (e.g. 44 CSS px) are often helpful; WCAG 2.5.5 enhanced target size is AAA and differs from Apple platform point guidance. Do not confuse AA focus not obscured with AAA focus appearance or enhanced non-obscuration. Reduced motion is an important design preference; WCAG 2.3.3 animation from interactions is AAA, while other motion/flashing/timing criteria can apply at A/AA.

## Test meaningful states

Check actual computed colors including opacity and backgrounds; use a reliable contrast calculator. Inspect accessible tree and semantics, tab order, focus visibility and modal behavior with keyboard, including sticky headers and overlays. Test zoom, text scaling, long labels, content clipping, supported themes and input modes. Test errors, loading, live announcements, drag alternatives, reduced motion and complete task paths. Verify representative browser/assistive technology combinations where available, not only DOM snapshots. Avoid treating a hover tooltip as the only accessible label or a pointer-only chart as the only data access.

Record exact page/state, criterion, method, environment, observed result and limitation. For full conformance, evaluate the applicable full pages and complete processes, accessibility-supported technologies and other normative conformance requirements; do not issue blanket claims based on this partial checklist. Applicable law or contractual requirements may differ.

## Sources

[WCAG 2.2](https://www.w3.org/TR/WCAG22/), [WAI-ARIA APG keyboard interface](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/), [W3C evaluating accessibility](https://www.w3.org/WAI/test-evaluate/) and [Apple accessibility HIG](https://developer.apple.com/design/human-interface-guidelines/accessibility) were rechecked December 13, 2026. Heydon Pickering's [Inclusive Components](https://inclusive-components.design/) is additional practitioner prior art; older examples need current pattern and browser verification. Automated tools detect some issues; manual and user evidence address different questions.
