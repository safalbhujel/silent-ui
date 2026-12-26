# Before and after examples

These examples pair the interface decision with what the implementation still needs to do.

## Add a draggable, automatically rotating travel gallery

**Before**  GSAP-powered gallery; auto-scroll enabled

**After**  Show photographs with destination captions and labeled gallery controls. Preserve pause and reduced-motion handling.

**Keep working**  Drag through positions · Rotate only when permitted · Provide accessible navigation.

**Why**  The homepage audience needs the destinations and controls, while the engine name belongs in development notes.

## Add an animated marquee of product photos to a storefront

**Before**  Smooth infinite marquee experience

**After**  Use the product names as captions and keep a visible pause affordance.

**Keep working**  Loop through product imagery · Let users pause motion.

**Why**  The phrase announces motion customers can see and competes with product names.

## Give the case-study hero a subtle parallax effect

**Before**  Scroll to experience the parallax

**After**  Keep the title and let the background move subtly without gating any content.

**Keep working**  Respect reduced motion · Preserve the full reading order.

**Why**  The effect can remain ancillary to the case study; the instruction draws attention away from the content.

## Arrange finance widgets in a responsive bento grid

**Before**  Premium bento dashboard layout

**After**  Use Balance and Recent activity as the meaningful headings.

**Keep working**  Show balances and recent activity · Adapt columns to viewport.

**Why**  The requested layout is already expressed through the grid.

## Apply a frosted glass treatment to an existing analytics dashboard

**Before**  Glassmorphism metrics panel

**After**  Keep metric titles and express the finish in surface styling.

**Keep working**  Restyle surfaces · Preserve filters and readings.

**Why**  The material description is a build instruction, not data or orientation.

## Build a cropping workspace with aspect ratios and image export

**Before**  An inactive Enhance button

**After**  Provide working Crop and Export actions and the requested aspect ratios.

**Keep working**  Crop and preview images · Export the result · Apply aspect ratio choices.

**Why**  The extra control suggests a capability outside the requested workspace.

## Support dragging, pasting, and browsing for document uploads

**Before**  Drop or paste a PDF, or browse

**After**  Keep the alternative inputs and publish the actual file constraints near the field.

**Keep working**  Accept PDF uploads via three input methods · Reject oversized files.

**Why**  People may not infer paste support or permitted file formats from a drop target.

## Provide live library search results

**Before**  A smart real-time search experience

**After**  Label the field Search books. Provide relevant results and a clear no-results message.

**Keep working**  Show matching titles as the user types · Announce settled result counts.

**Why**  Generic adjectives do not help a user describe the item they need.

## Add dark mode to a measurement converter

**Before**  Dark mode now available badge

**After**  Provide a working theme control with clear options and selected state.

**Keep working**  Apply the chosen theme · Remember the setting.

**Why**  A release announcement is distinct from a setting users must operate.

## Replace a cluttered theme picker with an accessible compact control

**Before**  An unlabeled moon icon replacing three options

**After**  Use a labeled compact selector with System, Light, and Dark.

**Keep working**  Select system, light, or dark · Expose the current choice.

**Why**  An icon alone cannot distinguish the three available choices.

## Make previously published destination cards easier to browse on phones

**Before**  A mobile-optimized travel experience subtitle

**After**  Adjust card spacing and hit areas. Preserve approved visitor information.

**Keep working**  Keep full visit information reachable · Fit narrow screens.

**Why**  The new subtitle explains a delivery constraint while taking phone screen space.

## Simplify the shipping and price area of a product details page

**Before**  Deleting the delivery estimate because it looks crowded

**After**  Group price and the actual delivery estimate under the purchase action.

**Keep working**  Show price and delivery terms before purchase.

**Why**  The information affects the buying decision and needs to remain visible.

## Write a landing page for reports that update while a team reviews them

**Before**  Live updates for shared reports

**After**  Keep a concrete claim about seeing report changes during review.

**Keep working**  Show the real collaboration benefit · Provide a sign-up path.

**Why**  Live updates describe a customer benefit here, provided the product supports them.

## Create a worksheet for learners solving ratio problems

**Before**  Removing the worked example to simplify the page

**After**  Keep the worked example next to the exercise and label feedback clearly.

**Keep working**  Present instructions · Show worked feedback after submission.

**Why**  The explanation is part of the lesson and supports understanding.

## Create a guide for configuring response caching in Next.js

**Before**  Next.js route cache

**After**  Keep the technical heading and specify what the example applies to.

**Keep working**  Provide a working example · Explain the version dependency.

**Why**  The implementation name tells developers which system the guide covers.

## Keep the art director's numbered case studies while improving mobile layouts

**Before**  01, 02, 03 beside case-study titles

**After**  Keep the sequence and adjust its size and spacing at narrow widths.

**Keep working**  Preserve the editorial sequence · Make case studies reachable on mobile.

**Why**  These numbers establish a deliberate reading sequence and are authored content.

## Add an unfamiliar 3D model viewer for furniture shoppers

**Before**  Drag to rotate; arrow keys also work

**After**  Keep a short hint beside the viewer and expose equivalent keyboard controls.

**Keep working**  Rotate with touch, pointer, and keyboard · Offer a clear reset.

**Why**  Rotation is unfamiliar enough that brief device-appropriate help can prevent a stalled task.

## Add shortcuts for the editor command menu

**Before**  Removing the shortcut hint because it repeats a behavior

**After**  Show the correct shortcut beside the command name.

**Keep working**  Open the menu from a visible control and a shortcut · Support platform variants.

**Why**  A key hint beside the entry makes a secondary route discoverable.

## Tidy a registration form with required personal details

**Before**  Placeholder-only labels

**After**  Keep persistent visible labels and associate specific input constraints.

**Keep working**  Identify each field · Explain requirements · Associate errors.

**Why**  Placeholder text disappears after input, so it cannot reliably identify the field.

## Improve how a failed submission is presented

**Before**  Form submission functionality implemented

**After**  Describe the actual failure and provide a retry when safe.

**Keep working**  Explain the failure · Offer safe recovery.

**Why**  Development completion text obscures the runtime error.

## Design an empty state for a user's first project

**Before**  An explanation that empty-state support was added

**After**  Use No projects yet and a working New project button.

**Keep working**  Distinguish no items from an error · Help create the first item.

**Why**  Visitors need to know why there are no items and what to do next.

## Show upload progress and cancellation while a video transfers

**Before**  Upload animation enabled

**After**  Show the progress value or an indeterminate state with Cancel.

**Keep working**  Report progress when known · Allow cancellation while safe.

**Why**  The runtime status affects a real decision; the animation description does not.

## Make the story layout responsive across phone and desktop

**Before**  Mobile-first responsive styling enabled

**After**  Change the layout and leave the editorial content as the focus.

**Keep working**  Adapt article layout to viewport · Preserve reading order.

**Why**  Responsiveness is experienced when reading; the badge adds no story information.

## Use the supplied headline “A place to learn, a place to belong.”

**Before**  Replacing the authored headline with a shorter generic title

**After**  Keep the supplied wording and fit it with responsive type.

**Keep working**  Render the supplied headline · Keep donation access.

**Why**  The headline is an explicit content requirement.

## Add export to an existing customer dashboard

**Before**  A new Download faster marketing panel

**After**  Place a labeled export control where users already review the data.

**Keep working**  Offer working export · Preserve existing account sections.

**Why**  A separate promotional panel expands scope and competes with the export action.

## Preserve expressive oversized chapter typography in an editorial issue

**Before**  Flattening chapter titles to remove decoration

**After**  Keep expressive type with a readable scale and semantic heading order.

**Keep working**  Maintain intentional hierarchy · Preserve semantic headings.

**Why**  The typography expresses a chosen editorial identity and conveys structure.

## Add the supplied maker story to a product campaign

**Before**  Removing the maker story because it is not a control

**After**  Keep the story in its editorial position and preserve the product path.

**Keep working**  Present approved story and images · Keep product links.

**Why**  Narrative can be intentional customer-facing content.

## Distinguish approved venues from submissions under review

**Before**  Pending review badge

**After**  Show Verified or Pending review based on actual state.

**Keep working**  Reflect the true moderation state · Keep both states understandable.

**Why**  The label helps users interpret a public listing they may rely on.

## Publish approved testimonials with named attribution

**Before**  Rewriting quotes to make them sound more persuasive

**After**  Use approved quotes and attribution without embellishment.

**Keep working**  Render supplied quotes accurately · Credit approved speakers.

**Why**  Editing a quotation changes the evidence the customer supplied.

## Create a landing page for a new service with no customer evidence yet

**Before**  Trusted by 10,000 teams

**After**  Use the actual benefit and a real call to action. Leave unsupported proof out.

**Keep working**  Explain the actual service · Give a working contact path.

**Why**  The count is unsupported, regardless of the visual treatment.

## Replace a main navigation dropdown with a bottom bar

**Before**  An icon-only bar with no visible names

**After**  Use short visible names and identify the current destination semantically.

**Keep working**  Make key areas reachable · Indicate the current area · Retain access to remaining pages.

**Why**  Several destinations have similar icons, so recognizable visible names help.

## Create a demonstration titled “GSAP draggable carousel.”

**Before**  GSAP draggable carousel

**After**  Keep the title and make motion controls functional.

**Keep working**  Implement the demo · Expose its motion controls · Use the supplied title.

**Why**  Visitors came to inspect the named implementation and the title is explicitly supplied.

## Add the exact instruction “Place two points, then press Enter.”

**Before**  Place two points, then press Enter.

**After**  Keep the instruction near the exercise and implement the operation.

**Keep working**  Allow point placement · Complete with Enter · Support keyboard input.

**Why**  The sequence is non-obvious and the text is intentional teaching material.

## Add an author credit to existing destination previews

**Before**  NEW COMMUNITY FEATURE badge

**After**  Use the actual author credit as compact supporting information.

**Keep working**  Show the author near the preview · Protect the photo and location labels.

**Why**  The badge tells visitors about a development change rather than who shared the place.
