# Audit a changed interface

1. Identify the affected surface, paths, and supported inputs. Save a baseline screenshot or describe the existing behavior when editing an established product.
2. Inventory new and modified visible elements. Include headings, labels, links, control groups, empty states, decoration, and UI that only appears after an action. Inspect accessible names independently.
3. Connect each element to an end-user purpose. Check duplicates and determine whether the element is visible primarily because the development brief mentioned it.
4. Record a disposition. Keep protected and explicitly authored material. Refine or replace when the purpose remains. Remove an unnecessary element only inside the authorized scope.
5. Exercise the changed feature through the ordinary entry point. Verify that links, buttons, state changes, loading, and recovery still work.
6. Check narrow and wide layouts where possible. Confirm focus visibility and order, keyboard operation, accessible names, meaningful announcements, and touch discoverability. Check reduced motion when motion changed.
7. Summarize meaningful findings or concrete verification gaps for the developer. Keep findings outside the end-user UI.

Use a rendered view when available. Source inspection can establish some semantics and behavior. It cannot establish visual hierarchy or interaction quality on its own.

| Severity | When to use it |
| --- | --- |
| High | A primary task is blocked, a supported input is excluded, or a misleading claim or control affects a consequential decision |
| Medium | People can finish the task, but irrelevant or unclear elements materially slow them down |
| Low | A localized repetition or decoration slightly weakens hierarchy |

A finding can record **location**, **observed element**, **user impact**, **severity**, **suggested disposition**, and the **exception or content to preserve**. Severity describes impact and does not authorize a deletion. Treat removal of accessibility, essential guidance, or approved content as a separate regression.
