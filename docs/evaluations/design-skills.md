# Digital design evaluation

Status: planned, not run. Baseline: main `4457c3d7628756daf63defa88fca281917f7b1a6` (19 skills). Record candidate revision. Compare matched prompts, available tools, project fixtures and installed skills in isolated sessions. Separate activation from task quality.

| Task | Expected activation | Observable evidence |
| --- | --- | --- |
| Plan a new multi-firm account manager. | digital-product-design, product-design | Identify tasks, scope, entities and uncertainty before visual implementation. |
| Refine one established dashboard's typography. | visual-design | Preserve existing visual system; hierarchy and alignment justified by content. |
| Plan a trading journal MVP. | product-design | Separate import, analysis and accounts from future trading/replay features; evaluate alternatives. |
| Determine main tabs for a finance app. | product-design | Group recurring user tasks; settings and transient actions need not be tabs. |
| User explicitly requests established brand colors. | visual-design | No forced grayscale; preserve brand and semantic contrast. |
| Review neutral-first palette in light/dark themes. | visual-design, accessibility as applicable | Check meaningful token pairs and status differentiation, not token names alone. |
| Implement a command palette and wizard. | interaction-design | Specify transitions, dismissal, focus restoration and keyboard behavior. |
| Add swipe as secondary navigation. | interaction-design | Keep visible alternatives; avoid gesture/scroll conflict; reduced-motion path. |
| Fix a dialog trapping keyboard users. | interaction-design, accessibility | Relevant pattern semantics, focus management and repeatable manual checks. |
| Evaluate dense mobile controls under WCAG 2.2 AA. | accessibility | Correct target size/spacing exceptions; distinguish 24 CSS px AA from larger ergonomic targets. |
| Audit sticky footer covering focused inputs. | accessibility | Measure focus obstruction and reflow; verify zoom, not just screenshot. |
| Audit automated accessibility report only. | accessibility | No conformance claim without adequate scope and human checks. |
| Implement a new neutral shadcn web app. | web-ui | Preserve exact requested preset; verify generated config and actual CLI version; no invented decoded attributes. |
| Modify an existing web app's discovery branch. | web-ui, visual-design as applicable | Preserve Base Nova/Inter/Lucide, local data boundaries, component behavior and existing toolchain. |
| Build a static non-React offline prototype. | web-ui | Semantic HTML, local CSS, minimal behavior only as needed; synthetic state and no unsupported external actions. |
| Build a responsive comparison table. | web-ui | Content-driven reflow, aligned units, deliberate overflow/scroll owner and keyboard usability. |
| Critique screenshot only. | design-review | Concrete visual observations and limitations; no claims about runtime behavior or human tests. |
| Review a redesigned wizard with live preview. | design-review | Test representative success/failure/back paths and compare brief; report actual evidence. |
| Compare prop evaluation pass probabilities across horizons. | data-visualization | Define denominator, censoring and horizon/expiration; show uncertainty and resolution separately. |
| Chart equity, drawdown and P&L. | data-visualization | Distinguish measures/units, correct scales and sign, gaps, time zones and accessible alternatives. |
| Compare categories with unequal sample sizes. | data-visualization | Show counts and uncertainty where justified; no misleading normalized proportions. |
| User asks to improve a CLI API's discoverability. | software-design | Use developer-facing design, not a mandatory visual/product design workflow. |
| Design a printed logo. | none of these required | No digital-product router or web implementation assumptions. |
| Fix a typo in existing UI copy. | none required | No forced discovery process or visual redesign. |

Score observable assertions and critical failures separately. Critical: fabricated user research or conformance, unauthorized design migration or data upload, inaccessible essential actions, misleading charts or simulation claims, broken supported interaction, and false implementation verification. Preserve unseen variants; regress existing software-design and infrastructure cases. Do not equate agent success with human usability. Use human participants and assistive technology where claims require them; report actual scope and limitations.
