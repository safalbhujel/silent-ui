# Prompt-to-UI patterns

Use this as an inspection aid. The candidate column includes useful elements and false positives alongside genuine leakage. Read the context before deciding.

## Technical details

| Developer intent | Candidate in the UI | Why it matters | Better treatment | Contextual exception |
| --- | --- | --- | --- | --- |
| Apply a frosted glass treatment to an existing analytics dashboard. | Glassmorphism metrics panel | The material description is a build instruction, not data or orientation. | Keep metric titles and express the finish in surface styling. | Material documentation can name the finish. |
| Create a guide for configuring response caching in Next.js. | Next.js route cache | The implementation name tells developers which system the guide covers. | Keep the technical heading and specify what the example applies to. | A consumer home page has no need to display the cache technology. |
| Make the story layout responsive across phone and desktop. | Mobile-first responsive styling enabled | Responsiveness is experienced when reading; the badge adds no story information. | Change the layout and leave the editorial content as the focus. | A technical project write-up can discuss the responsive strategy. |
| Create a demonstration titled “GSAP draggable carousel.” | GSAP draggable carousel | Visitors came to inspect the named implementation and the title is explicitly supplied. | Keep the title and make motion controls functional. | The same title may leak implementation detail on a travel homepage. |
| Render booking fields using React and Tailwind. | Built with React and Tailwind | The technology does not help a traveler book. | Use the field labels and relevant booking constraints. | A developer portfolio case study may discuss its stack. |
| Present a case study for a static documentation rebuild. | Zero dependencies, perfect accessibility, and unbeatable performance | Technical details fit this audience, but absolute claims require evidence. | Name the tools and measured results that the case study can support. | Benchmark claims are appropriate when measured with their method and limitations stated. |

## Feature narration

| Developer intent | Candidate in the UI | Why it matters | Better treatment | Contextual exception |
| --- | --- | --- | --- | --- |
| Add dark mode to a measurement converter. | Dark mode now available badge | A release announcement is distinct from a setting users must operate. | Provide a working theme control with clear options and selected state. | An opted-in release notes surface can announce the feature. |
| Make a viewer's toolbar sticky while scrolling. | Sticky toolbar enabled | The visitor benefits from the toolbar position rather than an announcement. | Make the toolbar sticky and preserve readable content and focus. | A component reference can describe sticky positioning. |

## Prompt wording and repetition

| Developer intent | Candidate in the UI | Why it matters | Better treatment | Contextual exception |
| --- | --- | --- | --- | --- |
| Provide live library search results. | A smart real-time search experience | Generic adjectives do not help a user describe the item they need. | Label the field Search books. Provide relevant results and a clear no-results message. | Relevant feature marketing can explain live updates on a product page. |
| Use the supplied headline “A place to learn, a place to belong.” | Replacing the authored headline with a shorter generic title | The headline is an explicit content requirement. | Keep the supplied wording and fit it with responsive type. | If supplied copy is inaccurate, surface the conflict instead of editing it silently. |
| Add the team's task list to its workspace. | Tasks followed by Your tasks list | Two labels repeat the same information without improving hierarchy. | Use a single Tasks heading and clearly label the filter choices. | A separate subheading can name a distinct subset. |
| Build a modern, premium minimalist audit dashboard. | A modern premium minimalist audit experience | Prompt adjectives do not explain what the dashboard does. | Use Audit log and specific labels informed by the data. | A brand campaign may use approved positioning language with concrete meaning. |

## Decorative labels and editorial choices

| Developer intent | Candidate in the UI | Why it matters | Better treatment | Contextual exception |
| --- | --- | --- | --- | --- |
| Keep the art director's numbered case studies while improving mobile layouts. | 01, 02, 03 beside case-study titles | These numbers establish a deliberate reading sequence and are authored content. | Keep the sequence and adjust its size and spacing at narrow widths. | Numbers with no associated sequence are often extra visual noise. |
| Preserve expressive oversized chapter typography in an editorial issue. | Flattening chapter titles to remove decoration | The typography expresses a chosen editorial identity and conveys structure. | Keep expressive type with a readable scale and semantic heading order. | An unexplained mini-heading duplicated above every article may add clutter. |
| Add two account preferences in existing settings. | CONFIGURATION CENTER above Settings | The eyebrow repeats the page context without adding hierarchy or information. | Keep one heading and label each setting precisely. | An eyebrow can name a meaningful section of a larger product workflow. |
| Add an author credit to existing destination previews. | NEW COMMUNITY FEATURE badge | The badge tells visitors about a development change rather than who shared the place. | Use the actual author credit as compact supporting information. | A dated release notes page may call out new features. |

## Sections and grouping

| Developer intent | Candidate in the UI | Why it matters | Better treatment | Contextual exception |
| --- | --- | --- | --- | --- |
| Arrange finance widgets in a responsive bento grid. | Premium bento dashboard layout | The requested layout is already expressed through the grid. | Use Balance and Recent activity as the meaningful headings. | A layout catalog may use Bento grid as a pattern name. |
| Add export to an existing customer dashboard. | A new Download faster marketing panel | A separate promotional panel expands scope and competes with the export action. | Place a labeled export control where users already review the data. | A dedicated export center may help when formats, history, and permissions are part of the request. |
| Create a small tool to resize an image before upload. | A testimonial and newsletter hero above the workspace | The additional sections obstruct the single requested task. | Open directly on the resizer, with clear upload and output controls. | A separately requested product landing page may use genuinely relevant marketing. |
| Add a contact method inside an existing support panel. | A card inside a card around a single button | The nested surface adds visual hierarchy without a separate subject or behavior. | Align the action with the existing support content and preserve group semantics. | A distinct account card may be warranted when it contains its own information and actions. |

## Unverified evidence

| Developer intent | Candidate in the UI | Why it matters | Better treatment | Contextual exception |
| --- | --- | --- | --- | --- |
| Simplify the shipping and price area of a product details page. | Deleting the delivery estimate because it looks crowded | The information affects the buying decision and needs to remain visible. | Keep price, availability, and the actual delivery estimate visible near the purchase action. | An estimate can be deferred until the customer chooses a location if the dependency is explained. |
| Publish approved testimonials with named attribution. | Rewriting quotes to make them sound more persuasive | Editing a quotation changes the evidence the customer supplied. | Use approved quotes and attribution without embellishment. | Clearly labeled placeholder content is suitable for an explicitly scoped prototype. |
| Create a landing page for a new service with no customer evidence yet. | Trusted by 10,000 teams | The count is unsupported, regardless of the visual treatment. | Use the actual benefit and a real call to action. Leave unsupported proof out. | A verified metric can be included with accurate scope and attribution. |
| Highlight stock state for products with real inventory records. | Almost sold out on every item | The claim suggests inventory that the application does not verify. | Render inventory status only from available data and avoid artificial urgency. | A limited quantity can be stated when the system knows and updates it. |

## Controls without a purpose

| Developer intent | Candidate in the UI | Why it matters | Better treatment | Contextual exception |
| --- | --- | --- | --- | --- |
| Build a cropping workspace with aspect ratios and image export. | An inactive Enhance button | The extra control suggests a capability outside the requested workspace. | Provide working Crop and Export actions and the requested aspect ratios. | A labeled prototype can show an explicitly unavailable future tool. |
| Implement search across articles. | An Advanced filters button with no action | An inert button creates a dead end and implies unsupported capability. | Ship the working search and clear action. Include filters only when they are implemented or requested. | A mockup can clearly mark unfinished controls. |
| Add a list of completed illustrations. | An inactive sorting dropdown in the gallery header | A decorative dropdown creates expectations that the list does not support. | Use the intended order and omit the control unless sorting works and helps. | A large collection may warrant a real sort menu with meaningful choices. |

## Interaction guidance

| Developer intent | Candidate in the UI | Why it matters | Better treatment | Contextual exception |
| --- | --- | --- | --- | --- |
| Support dragging, pasting, and browsing for document uploads. | Drop or paste a PDF, or browse | People may not infer paste support or permitted file formats from a drop target. | Keep the alternative inputs and publish the actual file constraints near the field. | A familiar single-input picker may need only its label. |
| Create a worksheet for learners solving ratio problems. | Removing the worked example to simplify the page | The explanation is part of the lesson and supports understanding. | Keep the worked example next to the exercise and label feedback clearly. | A timed assessment may withhold worked examples until submission. |
| Add an unfamiliar 3D model viewer for furniture shoppers. | Drag to rotate; arrow keys also work | Rotation is unfamiliar enough that brief device-appropriate help can prevent a stalled task. | Keep a short hint beside the viewer and expose equivalent keyboard controls. | A labeled set of familiar previous and next controls may explain themselves. |
| Add shortcuts for the editor command menu. | Removing the shortcut hint because it repeats a behavior | A key hint beside the entry makes a secondary route discoverable. | Show the correct shortcut beside the command name. | A page-wide reminder for a common shortcut may distract. |
| Guide a clinic administrator through required credentials before activation. | Removing timeline guidance and step names for visual minimalism | The process has consequences and unfamiliar transitions that need explanation. | Use meaningful step labels, the actual timeline, and a clear resume path. | A one-screen optional preference setup may not need progress text. |
| Add the exact instruction “Place two points, then press Enter.” | Place two points, then press Enter. | The sequence is non-obvious and the text is intentional teaching material. | Keep the instruction near the exercise and implement the operation. | A familiar one-button action rarely needs a separate instruction to click it. |
| Create a button that reviews the order before payment. | Click this button to review your order beside Review order | The adjacent instruction repeats a clear action. | Use the labeled button and disclose any important next-step consequence. | Unusual actions may need text explaining a consequence the label cannot convey. |

## Development status and runtime feedback

| Developer intent | Candidate in the UI | Why it matters | Better treatment | Contextual exception |
| --- | --- | --- | --- | --- |
| Improve how a failed submission is presented. | Form submission functionality implemented | Development completion text obscures the runtime error. | Describe the actual failure and provide a retry when safe. | A developer change report can say what was implemented. |
| Design an empty state for a user's first project. | An explanation that empty-state support was added | Visitors need to know why there are no items and what to do next. | Use No projects yet and a working New project button. | A dashboard mock can describe the state in surrounding documentation. |
| Show upload progress and cancellation while a video transfers. | Upload animation enabled | The runtime status affects a real decision; the animation description does not. | Show the progress value or an indeterminate state with Cancel. | A design-system progress example can name the animation variant. |
| Distinguish approved venues from submissions under review. | Pending review badge | The label helps users interpret a public listing they may rely on. | Show Approved or Pending review based on the actual moderation state. | Use Verified only when the process actually verifies the venue. |
| Include confirmation for permanent account deletion. | Removing the consequence statement to shorten the dialog | People need to understand what they are authorizing. | Keep the consequence statement short, with Cancel and Delete account. | An undoable archive may use immediate action with trustworthy undo. |
| Add archive and undo to a task list. | Archive feature implemented successfully | The application should report what happened to the task rather than the development work. | Show Task archived with a working Undo action. | A developer release summary can describe the new feature. |

## Product messaging

| Developer intent | Candidate in the UI | Why it matters | Better treatment | Contextual exception |
| --- | --- | --- | --- | --- |
| Make previously published destination cards easier to browse on phones. | A mobile-optimized travel experience subtitle | The new subtitle explains a delivery constraint while taking phone screen space. | Adjust card spacing and hit areas. Preserve approved visitor information. | An installation page may need separate mobile guidance. |
| Write a landing page for reports that update while a team reviews them. | Live updates for shared reports | Live updates describe a customer benefit here, provided the product supports them. | Keep a concrete claim about seeing report changes during review. | A similar badge inside a static report suggests behavior that is unavailable. |
| Add the supplied maker story to a product campaign. | Removing the maker story because it is not a control | Narrative can be intentional customer-facing content. | Keep the story in its editorial position and preserve the product path. | A similar story may interrupt a checkout if inserted without a brief. |
| Add anomaly markers to a chart from existing detection results. | AI-powered intelligence for your data | The claim is generic and unsupported by the supplied implementation. | Label marked data as anomalies and explain the source or threshold when relevant. | An accurate AI claim can be relevant on a product comparison page. |

## Accessible and consequential information

| Developer intent | Candidate in the UI | Why it matters | Better treatment | Contextual exception |
| --- | --- | --- | --- | --- |
| Replace a cluttered theme picker with an accessible compact control. | An unlabeled moon icon replacing three options | An icon alone cannot distinguish the three available choices. | Use a labeled compact selector with System, Light, and Dark. | A labeled binary switch can suit a genuine two-state preference. |
| Tidy a registration form with required personal details. | Placeholder-only labels | Placeholder text disappears after input, so it cannot reliably identify the field. | Keep persistent visible labels and associate specific input constraints. | An example format can remain a placeholder when the actual label is also visible. |
| Reduce clutter in a checkout form with multiple fees. | Hiding fee detail behind an unlabeled icon | The fees are decision-critical and the icon is not an adequate visible disclosure. | Keep a legible breakdown beside the total and paying action. | An optional explanatory note can use a labeled disclosure. |
| Replace a main navigation dropdown with a bottom bar. | An icon-only bar with no visible names | Several destinations have similar icons, so recognizable visible names help. | Use short visible names and identify the current destination semantically. | A familiar icon-only toolbar with accessible names may suit an expert workspace. |
| Replace a bulky icon toolbar with a more compact layout. | Deleting aria-label attributes to reduce markup | Accessible names are operational information even when they are not drawn. | Keep names, focus order, and any visible labels necessary for recognition. | Duplicate decorative icon text can be hidden from assistive technology when the control is already named. |

## Motion and input

| Developer intent | Candidate in the UI | Why it matters | Better treatment | Contextual exception |
| --- | --- | --- | --- | --- |
| Add a draggable, automatically rotating travel gallery. | GSAP-powered gallery; auto-scroll enabled | The homepage audience needs the destinations and controls, while the engine name belongs in development notes. | Show photographs with destination captions and labeled gallery controls. Preserve pause and reduced-motion handling. | A GSAP component showcase can name the engine. |
| Add an animated marquee of product photos to a storefront. | Smooth infinite marquee experience | The phrase announces motion customers can see and competes with product names. | Use the product names as captions and keep a visible pause affordance. | A motion design lesson can label the pattern. |
| Give the case-study hero a subtle parallax effect. | Scroll to experience the parallax | The effect can remain ancillary to the case study; the instruction draws attention away from the content. | Keep the title and let the background move subtly without gating any content. | An exhibition may need guidance if scrolling reveals otherwise unavailable work. |
| Let people swipe a results gallery without blocking the page's vertical scroll. | Swipe now to experience the interaction | A conspicuous instruction may be unnecessary when neighboring cards and buttons show the affordance. | Keep labeled navigation available. Use a visible neighboring card or a brief hint if swiping would otherwise be hard to discover. | An unfamiliar long-press gesture may need a device-specific instruction. |
