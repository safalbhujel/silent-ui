# Worked interface decisions

## Keyboard and touch in an existing gallery

A travel page already has approved destination captions. The request adds swiping and optional autoplay while preserving links to trail details.

- Remove the proposed “Smooth autoplay enabled” banner. Keep the captions and links. Use labeled previous and next buttons, a pause control for autoplay, and an item count announced when users navigate.
- Add a short swipe hint if the layout gives people no other way to discover the gesture. Keep vertical scrolling available. Respect reduced-motion settings and initialize without autoplay for those users.
- Check a deliberate swipe, a vertical scroll that starts on the gallery, keyboard operation, and pause. Confirm that moving focus or navigating to a new item leaves the active destination link usable.

## Export inside an account dashboard

The team adds CSV export for the filtered results. Existing sections, date filters, and rows are already in use.

- Put “Export filtered results” near the filters. Preserve the dashboard sections and field labels. Omit the proposed “Export faster” panel.
- If generating the file takes time, give real runtime feedback. When export fails, explain what happened and provide a safe retry if available. Keep the filters and their current values through either outcome.
- Check that the downloaded rows match a non-default filter and that failure feedback can be found with a keyboard or assistive technology.

## An approved headline with an unsupported claim

An approved launch headline names the product. Supporting draft copy claims “Trusted by 10,000 teams,” but there is no approved source for that count.

- Keep the headline and the deliberate typography. Ask for support for the count or flag the draft line in the handoff. A real product benefit can stand alongside the headline when editing that copy is in scope.
- In a prototype that explicitly needs sample proof, label it as sample. In public copy, use attributable evidence and state the scope of measured results.

## A technical tutorial with a working example

A developer tutorial titled “Next.js route cache” includes a code example, a version requirement, and a button to clear the example cache.

- Keep the implementation name and version requirement because they tell the reader what the example covers. Replace “Caching functionality implemented” with state that reflects the example, such as whether the cache was cleared.
- Make the clear action work in the demo. If it changes actual application data or requires permissions, state the scope before action and preserve recovery where available.
