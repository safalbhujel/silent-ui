---
name: silent-ui
description: Catch prompt-to-UI leakage when building or reviewing frontend interfaces. Separate implementation requirements from end-user content, remove redundant interface elements, and keep the controls, feedback, accessibility, and visual expression the product needs.
license: MIT
---

# Silent UI

Implement the requested experience. Add interface copy and elements when they serve the person using it.

## Before editing

Read the requested change and the nearby interface. Identify the audience, the task, and what must remain intact. Classify the relevant instructions internally.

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
- **Remove** elements that only echo the brief, announce the implementation, or create a false impression of functionality.

Use this test for ambiguous choices. Would the element make sense to someone who never read the development prompt?

Protect explicit copy, authored material outside scope, navigation, accessible names and semantics, form labels, required input guidance, meaningful statuses, loading and empty states, errors and recovery, privacy and safety information, pricing, availability, and genuine product evidence. Preserve interaction guidance when discovery differs by keyboard, touch, or pointer. Keep intentional visual and editorial expression. Ground claims and controls in the actual product.

When priorities conflict, protect applicable requirements first, then the editable scope and explicit request, then functionality, usability, accurate content, and brand. Reduce clutter only after those needs are met.

## Before handing back

Review the changed surface in context. Check the task flow, the visible and accessible labels, keyboard and touch discoverability, and any revised error or loading states. Inspect the rendered result when possible. Keep audit notes in the developer handoff. Identify render or behavior checks you could not perform.

## References

- [Decision rules](references/decision-rules.md) for ambiguous elements and conflicting needs.
- [Context guide](references/context-guide.md) when the same wording might be useful to a different audience.
- [Anti-patterns](references/anti-patterns.md) for likely leakage during a targeted review.
- [Worked examples](references/examples.md) for before-and-after decisions across products.
- [Audit protocol](references/audit-protocol.md) for a requested audit or a broad interface change.
