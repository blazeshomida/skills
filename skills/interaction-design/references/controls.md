# Interaction contracts

## Choose by purpose

| Pattern | Contract to establish |
| --- | --- |
| Navigation | Meaningful destinations, current location, history/back behavior; use links for destinations. |
| Tabs | Related views in one context; distinguish tab focus, selection and activation. |
| Menu | Commands or actions; application menu keyboard conventions differ from a list of navigation links. |
| Dialog / sheet | Entry focus, modal versus nonmodal behavior, dismiss/cancel rules, focus restoration and safe scrolling. |
| Combobox / command palette | Query, results, active option, selection, keyboard behavior, empty state and escape. |
| Form / wizard | Validation, progress, previous/next, drafts and back behavior, final submission and recovery. |
| Drag / swipe | Visible non-drag alternative, input ownership, cancellation, threshold, scroll conflict and focus behavior. |

Inspect the actual primitive and applicable platform pattern. On web, use native controls when they fit; ARIA does not implement behavior. Consult the exact APG pattern, not merely a similarly styled component. Modal dialogs normally keep focus within the active modal and restore it on close to the invoker or another logical element; verify exceptions when the invoker disappears. Do not put application menu roles on ordinary navigation solely because it looks like a menu.

Define transitions explicitly. For a matching wizard, each step needs an understandable goal, visible navigation and submission status. Back/dismiss behavior must preserve or discard state intentionally. If the same product uses a command palette and wizard, align shared presentation and dismissal conventions where appropriate without confusing their distinct tasks. Swipe can be a secondary convenience, not the only way to move between steps.

## Feedback, motion and interruption

Communicate pending work without pretending success; distinguish disabled from unavailable and explain consequential restrictions. Prevent unintended repeated submissions, permit cancellation when meaningful, and preserve input on recoverable errors. Do not promise undo of irreversible operations. Use confirmation or review for consequential actions in proportion to risk.

Use motion to clarify relationships, progress or state changes. Prefer a short transition that does not obstruct input; avoid making users wait for decorative motion. Reduce or remove nonessential movement for reduced-motion preferences, preserving the same information and access. Do not assume CSS alone covers JavaScript animation. Test both motion settings, focus after animation, rapid repeated actions, touch scrolling and interruption.

## Research basis

[Don Norman, Affordances and Design](https://jnd.org/affordances-and-design/) distinguishes perceivable action cues from actual possibilities; [Nielsen's heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/) support feedback, consistency, control and recovery. [Apple HIG gestures](https://developer.apple.com/design/human-interface-guidelines/gestures), [motion](https://developer.apple.com/design/human-interface-guidelines/motion) and [accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility) inform native platform interaction; do not substitute native recommendations for WCAG. [WAI-ARIA APG keyboard interface](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/) and [APG patterns](https://www.w3.org/WAI/ARIA/apg/patterns/) guide web keyboard and semantic contracts. [MDN reduced motion](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-reduced-motion) documents the web preference. Val Head's interface animation work remains further reading; full book not consulted. Rechecked relevant sources December 13, 2026.
