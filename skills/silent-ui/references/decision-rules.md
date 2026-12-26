# Decide what the interface needs

Prompt-to-UI leakage occurs when the product repeats a development instruction that has no audience-facing role. A heading about React can orient someone reading a React tutorial. The same heading in a payment form adds no help with payment. Judge the element in its actual product, location, and state.

## Establish a purpose

For the proposed element, state one concrete purpose and the person who benefits. Useful answers include identifying the selected view, explaining an unfamiliar gesture, disclosing a cost before commitment, and setting an intentionally expressive brand tone. If the only answer is that the prompt requested the underlying feature, express that feature through the interface itself.

Check the surrounding elements before choosing a treatment. One heading can establish context for several controls. An empty state can explain missing data and offer a single useful next action. An accessible name gives a screen reader a label. A visible label may still be necessary for recognition or for talking someone through the interface.

## Choose a disposition

| Decision | Apply it when | Example |
| --- | --- | --- |
| Keep | The element is explicitly authored or serves a concrete purpose. | “Changes apply after publication” explains a consequential delay. |
| Refine | The purpose is sound and the presentation is imprecise. | Change “Something went wrong” to “Upload failed. Try again.” when retry is available. |
| Replace | A different element communicates the same purpose more directly. | Put “Ctrl+K” beside Search in the command menu instead of adding a page-wide banner. |
| Remove | The element supplies no information, action, orientation, or intended expression. | Remove “Responsive layout enabled” from a recipe page. |

## Resolve common conflicts

- **Explicit copy and generic phrasing.** Preserve exact user-supplied copy within scope. Flag a suspected conflict to the developer when the copy is inaccurate, inaccessible, or has a material consequence.
- **Compactness and identification.** Keep a useful visible label when an icon would be ambiguous. Scope tooltips to secondary help and make essential instructions available without hover.
- **Motion and discovery.** Use visible adjacent items and standard controls for a familiar carousel. Provide pause controls where needed. Explain keyboard and touch operation where a bespoke interaction would otherwise be hard to find.
- **Decoration and intent.** Keep visual composition that supports editorial rhythm, mood, or brand. Remove decorative numbers or labels added because a scaffold had room for them.
- **Evidence and persuasive copy.** Preserve authorized, attributable proof. Request or omit missing evidence. A prototype fixture should be recognizable as sample data.
- **Existing interfaces.** Work within the changed surface. Preserve established copy and behavior unless a change is needed for the requested outcome. An audit can report problems across its stated scope. Apply fixes only where the user authorized changes.
- **Quality and scope.** If removing a wrapper alters visual order, focus, semantics, error recovery, or layout responsiveness, preserve its useful function before removing it. Verify the change from the user's entry point.
