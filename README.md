<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./docs/assets/hero-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="./docs/assets/hero-light.png">
  <img src="./docs/assets/hero-light.png" width="1200" alt="silent/ui. Your prompt is not your product. A search brief becomes a labeled search field and matching book titles.">
</picture>

# Silent UI

**Your prompt is not your product.**

Implement the experience. Don't narrate the instructions.

Silent UI is an [Agent Skill](https://agentskills.io/specification) that helps coding agents spot **prompt-to-UI leakage**. A brief can specify React, a responsive layout, or drag behavior. The finished interface should express those decisions through working features and show people the labels, guidance, and feedback they need.

[Install](#install) · [Open the showcase](https://safalbhujel.github.io/silent-ui/showcase/) · [Read the skill](./skills/silent-ui/SKILL.md) · [Explore the evaluations](./evals/README.md) · [Watch the animated banner](./docs/assets/hero-motion.gif)

## See the difference

> Add live search to a library catalog. Filter the results as people type.

<img src="./docs/assets/prompt-leakage-demo.gif" width="1100" alt="Catalog search before and after removing the implementation banner. Typing Earthsea still returns A Wizard of Earthsea.">

The example removes “Search experience enabled” and “Smart live filtering responds as you type.” The search label, Clear button, matching titles, result count, and no-results message remain. The live search animation and comparison images use the [hand-built showcase](#run-the-showcase).

| Interface | What can go | What earns its place |
| --- | --- | --- |
| Gallery | The animation library's name on a travel page | Destination captions, Previous and Next, and a short gesture hint |
| Dashboard | A heading that calls the layout a “premium bento dashboard” | The date filter, visit total, and chart |
| Image editor | A banner announcing that cropping is enabled | The aspect-ratio selector and crop preview |

<img src="./docs/assets/gallery-comparison.png" width="1100" alt="Two views of Field trails. The second removes the interactive gallery banner and retains the illustrated destination, gesture hint, and Previous and Next buttons.">

<img src="./docs/assets/dashboard-comparison.png" width="1100" alt="Two views of Visit summary. The second removes promotional layout copy and retains the date range, sample totals, and chart.">

<img src="./docs/assets/image-editor-comparison.png" width="1100" alt="Two views of Crop preview. The second removes the implementation banner and retains the aspect ratio selector and cropped image.">

## Install

Use the [Skills CLI](https://github.com/vercel-labs/skills) with Node.js 22.20 or newer. Run the install from the project where you use your coding agent.

```sh
npx skills add safalbhujel/silent-ui --skill silent-ui
```

Add <code>-g</code> for a user-level install. In Windows PowerShell, use <code>npx.cmd</code> if the execution policy blocks <code>npx.ps1</code>.

To try a local checkout, run this from the Silent UI repository. From another project, replace <code>.</code> with the path to the checkout.

```sh
npx skills add . --skill silent-ui
```

You can also copy the entire [installable skill directory](./skills/silent-ui), including its license and references, to your agent's project skill directory.

| Host | Project path |
| --- | --- |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | <code>.agents/skills/</code> |
| [Claude Code](https://code.claude.com/docs/en/skills) | <code>.claude/skills/</code> |
| [Grok Build Agents Window](https://docs.grok.com/build/agents-window/skills) | <code>.agents/skills/</code> or <code>.cursor/skills/</code> |
| [Antigravity](https://antigravity.google/docs/skills/) | <code>.agents/skills/</code> |
| [OpenCode](https://opencode.ai/docs/skills/) | <code>.agents/skills/</code> or <code>.opencode/skills/</code> |

## Use Silent UI

**Build a feature**

> Use Silent UI to add keyword search to the catalog. Preserve the existing filter bar and give people a useful response when there are no matches.

**Review a change**

> Audit the new settings page with Silent UI. Check for repeated labels, unclear controls, and missing recovery feedback. Keep the established account copy.

<img src="./docs/assets/workflow.gif" width="1100" alt="Four steps in a Silent UI review: understand the brief, check each element's purpose, keep or improve what's useful, and test the rendered interface.">

1. **Understand the brief.** Identify the audience, the task, the requested changes, and the material already approved.
2. **Check each element's purpose.** Decide whether it helps with an action, a decision, orientation, feedback, or intentional expression.
3. **Keep, refine, replace, or remove.** Preserve authored copy, useful controls, accessible labels, and consequential information.
4. **Test the finished interface.** Check the rendered result, supported inputs, and relevant success, empty, and error states.

## Context changes the decision

<img src="./docs/assets/decision-examples.png" width="1100" alt="Three examples show when to remove an animation-library label, keep rotation instructions, or refine a file-upload hint.">

- **Remove** “GSAP-powered gallery” from a destination gallery. Keep it when the animation library is the subject of a component demo.
- **Keep** “Drag to rotate. You can also use the arrow keys.” where shoppers might miss how to operate a 3D viewer.
- **Refine** “Upload your files here” to explain the supported file type, size limit, and available ways to add a file.

The [decision rules](./skills/silent-ui/references/decision-rules.md), [context guide](./skills/silent-ui/references/context-guide.md), and [worked examples](./skills/silent-ui/references/examples.md) explain where those choices change.

## Run the showcase

Open the [live showcase](https://safalbhujel.github.io/silent-ui/showcase/) or serve it locally from the repository root with Python 3.11 or newer.

```sh
python -m http.server 8000 --bind 127.0.0.1
```

Open [localhost:8000/showcase](http://localhost:8000/showcase/) for six working interface comparisons and ten decision scenarios. The showcase runs in the browser with illustrative data.

## Evaluate and contribute

The [53 evaluation cases](./evals/cases.json) test implementation leakage, legitimate exceptions, accessibility, and changes to established interfaces. The [100-point rubric](./evals/rubric.md) scores observed functionality, leakage, element necessity, usability, and preservation. See the [evaluation protocol](./evals/README.md) and [results](./evals/results/README.md) for the evidence behind any comparison.

Run the same checks used by [CI](./.github/workflows/validate.yml):

```sh
python -B scripts/validate-skill.py
python -B scripts/validate-evals.py
python -B -m unittest discover -s tests -v
node --check showcase/script.js
```

The [Agent Skills reference validator](https://agentskills.io/specification#validation) can also check the package with <code>skills-ref validate skills/silent-ui</code>. Use the [contribution guide](./CONTRIBUTING.md) for reports and changes, and [SECURITY.md](./SECURITY.md) for sensitive reports.

<details>
<summary>Repository layout and publishing</summary>

| Path | Contents |
| --- | --- |
| [skills/silent-ui](./skills/silent-ui) | Installable skill and on-demand references |
| [showcase](./showcase) | Static examples and decision playground |
| [docs/assets](./docs/assets) | README artwork and captured demonstrations |
| [evals](./evals) | Evaluation cases, rubric, and results |
| [scripts](./scripts), [tests](./tests) | Validators and tests |

The [Pages workflow](./.github/workflows/pages.yml) publishes the showcase and its downloadable documentation from the official repository. See [GitHub releases](https://github.com/safalbhujel/silent-ui/releases) and the [changelog](./CHANGELOG.md) for release notes.

</details>

---

<img src="./docs/assets/logo.svg" width="22" height="22" alt="Silent UI mark"> Created by **safalbhujel** · [MIT license](./LICENSE)
