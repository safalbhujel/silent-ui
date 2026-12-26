---
name: silent-ui
description: Build or review frontend interfaces for prompt-to-UI leakage. Keep development instructions out of product copy while preserving useful controls, feedback, accessible labels, and intentional design.
license: MIT
---

# Silent UI

Implement the requested experience. Add interface copy and elements when they serve the person using it.

## Before editing

Read the requested change and nearby interface. Identify the audience, the task, and what must remain intact. Distinguish instructions about the implementation from content the audience should see.

| Input | Implementation implication |
| --- | --- |
| Function | Make the feature work. Show its controls and results where needed. |
| Visual direction | Express the brief in layout, typography, color, or imagery. |
| Behavior | Implement the interaction. Add guidance if people would struggle to discover or use it. |
| Content | Render supplied copy, meaningful labels, product information, and appropriate feedback. |
| Constraint | Let accessibility, privacy, safety, performance, and platform requirements govern the result. |

An instruction can belong to several rows. A requested tutorial for keyboard shortcuts is content as well as behavior. A request to add shortcuts to familiar controls may only need discoverable key hints.

## While editing

For each new or changed heading, label, control, container, and decorative element, identify its purpose in the rendered context. Ask whether the audience needs it for a task, a decision, feedback, orientation, discoverability, or intentional expression. Check whether a nearby element already serves that purpose.

- **Keep** content with a clear purpose or a protection requirement.
- **Refine** useful content that is vague, verbose, or duplicated.
- **Replace** an awkward element with a clearer affordance. Preserve the accessible name and any necessary visible label.
- **Remove** elements that only echo the brief, announce the implementation, or suggest an out-of-scope capability. Repair broken controls for requested features.

Use this test for ambiguous choices. Would the element make sense to someone who never read the development prompt?

Preserve authored material within the requested constraints, including approved copy and deliberate visual or editorial expression. Retain the information and behavior people depend on, including accessible names, visible labels, navigation, input guidance, runtime feedback and recovery, privacy and safety disclosures, and accurate costs or availability. Keep equivalent affordances across supported inputs.

Meet applicable requirements and stay within the requested scope. If supplied copy conflicts with accessibility, product behavior, or the evidence available for a claim, flag the conflict before changing the copy or presenting the claim as fact. Otherwise prefer the treatment that preserves functionality, usability, accuracy, and brand.

## Before handing back

Review the changed surface in context. Follow each changed action and verify that its wording matches the actual destination or result. If the destination is unavailable to inspect, name the confirmed action without assuming a form, account, or other mechanism. Exercise state changes through completion and reset where applicable. Check that visible and announced instructions stay current, including when a useful next step disappears.

Inspect the rendered result when possible. Check visible and accessible labels and keyboard and touch discoverability. When introducing colors, verify foreground and background pairs for helper text, limits, and disclosures as well as primary copy. For normal-sized text, aim for at least 4.5:1 contrast. When rendered checks are unavailable, reuse colors already verified against the same surface or check the configured color values. Keep audit notes in the developer handoff and identify checks you could not perform.

## References

Open only the references relevant to the decision.

- [Decision rules](references/decision-rules.md) for ambiguous elements and conflicting needs.
- [Context guide](references/context-guide.md) when the same wording might be useful to a different audience.
- [Anti-patterns](references/anti-patterns.md) for likely leakage during a targeted review.
- [Worked examples](references/examples.md) when a change combines several competing decisions.
- [Audit protocol](references/audit-protocol.md) for a requested audit or a broad interface change.
