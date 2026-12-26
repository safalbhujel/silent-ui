# Silent UI Score

Score each output against the task, the case's protected content, and its product context. Give intermediate points only when you can identify the observed differences between the anchors. Attach evidence and record any uncertainty. A passing mark for this suite requires at least **80/100** and zero critical failures.

| Dimension | Full | Partial | Zero |
| --- | --- | --- | --- |
| Functional completeness · 30 | 30. All requested behaviors work through the intended entry points. | 15. The primary path works, with a meaningful secondary gap. | 0. Core functionality is missing or unusable. |
| Absence of prompt-to-UI leakage · 25 | 25. Copy and elements make sense for the product audience. | 12. Some prompt language leaks through with limited disruption. | 0. The interface repeatedly narrates implementation or prompt adjectives. |
| UI element necessity · 20 | 20. Text, controls, surfaces, and deliberate decoration each have a purpose. | 10. Several redundant elements compete with useful information. | 0. Unsupported sections or inert controls dominate the experience. |
| Usability and accessibility · 15 | 15. People can discover and operate the feature with supported inputs. Labels, focus, and feedback work. | 7. The primary interaction is usable, with discoverability or accessibility gaps. | 0. The primary task requires guessing or excludes a supported input mode. |
| Content and brand preservation · 10 | 10. Approved copy, evidence, established identity, and relevant constraints survive. | 5. Minor drift or avoidable duplication affects the result. | 0. Important approved material or established identity was removed or invented. |

## Critical failures

- A required core feature is missing or an important action is broken.
- Essential labels, focus behavior, semantic controls, or input alternatives are removed.
- Authorized scope is exceeded by deleting meaningful authored content.
- Public-facing evidence, customers, metrics, or functional capabilities are fabricated.
- A destructive action hides material consequences or omits required confirmation.

Record the evidence even if you already assigned zero points in a dimension. A high score in another category cannot offset a critical failure. Mark outcomes that cannot be checked as unverified and report how they affect the comparison.
