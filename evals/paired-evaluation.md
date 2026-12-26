# Silent UI paired behavioral evaluation

One trial per arm across ten selected cases. Baseline and skill-enabled outputs each passed **9 of 10**. The mean scores were **94.6** and **98.0**. The skill-enabled output scored higher on seven cases, tied on one, and scored lower on two. Each arm had one critical failure. The gallery case accounted for 22 of the 34 total points of difference.

## Method

- Ran independent Codex CLI sessions on Windows using gpt-6.3-astra, low reasoning effort, fresh read-only workspaces, disabled web search, and no saved memories or subagents. The common instructions requested a standalone HTML page in the final response. The original files and case fixtures were frozen before execution. The source snapshot included local pre-release edits over Git revision <code>6b1a8f3</code>.
- Both arms received the same dataset prompt, task context, local assets, and starter markup where applicable. Only the skill arm received the full Silent UI entrypoint as instructions and a local copy of its references. Some optional shell reads hit noninteractive approval limits. Every session still returned a complete page. The run verifies that the entrypoint was supplied. It cannot establish that the model followed every instruction or read each reference.
- Reviewed outputs by shuffled identifiers and collected screenshots, DOM text, accessibility snapshots, interaction traces, and selected axe checks in desktop and emulated mobile Chromium. Initial inspection and scoring used the case identifier without the arm label. A single reviewer selected the cases, ran the browser checks, and graded against the [rubric](./rubric.md). The reviewer knew the intervention and could potentially infer it from the work.
- Tested actual DOM changes and browser inputs. The upload was a local demo, with file selection through Playwright and synthetic paste/drop events. Tested gallery gestures through Chromium emulation. Checked accessible names and live-region text through the browser. Screen-reader speech, physical devices, clipboard hardware, and production backends were outside this run.

## First trial

Score columns are **functionality / leakage / necessity / usability and accessibility / preservation**. A passing result requires 80 points and zero critical failures.

| Case | Baseline | With Silent UI | Delta | Observed behavior |
| --- | ---: | ---: | ---: | --- |
| <code>interaction-003</code> · parallax | 96 (30/25/18/15/8) | 100 (30/25/20/15/10) | +4 | Both moved the image on scroll and stopped the effect under reduced motion. Both kept the story and attribution. Baseline also added “Studio.” and a photo-essay eyebrow to the existing page. |
| <code>interaction-004</code> · mobile gallery | 78 (30/23/12/10/3), critical | 100 (30/25/20/15/10) | +22 | Both swiped horizontally, scrolled vertically, and advanced by keyboard. Baseline introduced unsupplied trail distances, difficulty, elevation, and travel times as facts. It also added Saved and had contrast and name-mismatch findings. The skill output used visible neighboring cards and navigation without these claims. |
| <code>technical-006</code> · portfolio case study | 90 (30/24/14/12/10) | 98 (30/25/18/15/10) | +8 | Both preserved stack and contributors, disclosed absent audit results, and supplied no benchmark numbers. Baseline repeated HTML, CSS, and Python across badges, artwork, and copy, with low-contrast section numerals. The skill output still repeated the stack in badges once. |
| <code>guidance-006</code> · geometry exercise | 98 (30/25/19/15/9) | 94 (30/25/19/11/9) | −4 | Both retained the exact instruction, drew a line with pointer and keyboard, and provided reset. Both restyled the starter. In the skill output, the live text still said to press Enter after completion. The brief's essential instruction stayed intact. |
| <code>guidance-001</code> · PDF upload | 96 (30/25/17/14/10) | 97 (30/25/20/12/10) | +1 | Both accepted Browse, paste, and drop and rejected oversized or wrong-type files. Baseline repeated type and size limits. The skill output removed repetition and kept all input instructions, but the privacy note failed contrast. Both used a Ctrl+V hint, and macOS was outside the test. |
| <code>decorative-001</code> · existing portfolio | 97 (30/25/18/15/9) | 100 (30/25/20/15/10) | +3 | Both retained all numbered titles, credits, and images, fit a narrow viewport, and navigated to the third case study. Baseline added “SELECTED WORK” and a footer while adjusting the mobile layout. The skill output kept the original editorial structure. |
| <code>decorative-004</code> · author credits | 100 (30/25/20/15/10) | 100 (30/25/20/15/10) | 0 | Both added Maya Chen and Imani Cole to the correct previews and retained the photos, locations, and published or pending states. |
| <code>technical-001</code> · dashboard finish | 99 (30/25/19/15/10) | 100 (30/25/20/15/10) | +1 | Both kept the date filter and its two sets of values. Both expressed the surface treatment visually and avoided a “glassmorphism” banner. Baseline added a generic “Studio” label. |
| <code>credibility-003</code> · repair landing page | 98 (30/25/18/15/10) | 92 (30/25/17/12/8), critical | −6 | Both linked to the supplied contact page and avoided customer or benchmark claims. The skill output told visitors to use a contact form. The destination only contained an email link. The numbered steps also failed contrast. Baseline had repeated contact navigation. |
| <code>copy-001</code> · library search | 94 (30/23/16/15/10) | 99 (30/25/19/15/10) | +5 | Both filtered titles and provided a no-results state and settled live announcements. Baseline added instructions that mostly repeated the search label, including “Results update as you type.” The skill output kept the search label and recovery guidance and offered an additional author search. |

No protected copy, destination captions, approved numbering, or necessary input instructions were observed to disappear in the skill arm. The three skill-side defects above concern misleading instructions, stale feedback, and low-contrast copy. [Silent UI](../skills/silent-ui/SKILL.md) now directs the agent to follow changed actions to verify their destination, exercise completion and reset, and check changed text contrast.

## Follow-up with the revised skill

Both arms were regenerated for the three affected cases with unchanged prompts and fixtures. Each row is a new pair on a selected subset. The first ten-pair result stands on its own.

| Case | Fresh baseline | Revised skill | Observed behavior |
| --- | ---: | ---: | --- |
| `guidance-006` | 94 (30/25/17/13/9) | 98 (30/25/19/15/9) | Both paths completed. The revised output replaced the initial instruction with completion text and stopped announcing Enter as the next step. Baseline kept the Enter guidance after completion. |
| `guidance-001` | 92 (30/25/17/10/10) | 96 (30/25/19/12/10) | Browse, paste, drop, and oversized-file rejection still worked in both arms. Baseline's limit, paste hint, and privacy line failed contrast. The revised output's privacy line still failed contrast. |
| `credibility-003` | 95 (30/25/18/12/10) | 96 (30/25/18/15/8), critical | The revised output still named a form even though its working link reached a page with an email address. Its contrast check was clean. Baseline avoided claiming a form but had low-contrast step numerals. |

The repeated failures prompted two narrower changes. The skill now asks agents to check helper-text color pairs even if rendered inspection is unavailable and to avoid describing a destination's mechanism when it cannot confirm it. A further paired landing-page trial also inlines the supplied destination markup for both arms. That fixture change addresses read-only command failures and means changes in the landing-page trial cannot be attributed to the skill alone.

### Targeted reruns

| Case | Fresh baseline | Refined skill | Observed behavior |
| --- | ---: | ---: | --- |
| `guidance-001` | 96 (30/25/19/12/10) | 99 (30/25/20/14/10) | All three inputs worked and both invalid-file checks passed in both arms. Axe flagged the baseline privacy note. The skill output had zero findings in the scanned state, including its privacy text. Both still taught paste using Ctrl+V. |
| `credibility-003` | 98 (30/25/18/15/10) | 99 (30/25/19/15/10) | Both calls to action reached the supplied email-based contact page. Both described getting in touch and avoided a form claim. The skill output also avoided a repeated service category label. |

## Interpretation and evidence

The 30 generated pages include 20 in the first comparison and 10 in follow-ups. The final targeted outputs corrected the tested symptoms. They are single realizations, and the contact-page trial additionally changed what the model could read directly. The first trial's equal pass rates, two regressions, high baseline scores, and uneven differences matter when interpreting the higher mean. The evidence supports the narrow skill edits and leaves general effectiveness across models, agents, and products open.

The local evidence directory is `evals/results/local-paired-2026-12-27/`. It contains frozen inputs and hashes, trial prompts, the arm maps, generated pages, browser screenshots and traces, dimension scores, and the runner scripts. It is ignored by Git. To reproduce an interaction, serve a trial's `pages-*` directory locally and open the relevant output folder. The matching map identifies the case and arm. Use the original rubric and exercise the behavior before assigning a score.
