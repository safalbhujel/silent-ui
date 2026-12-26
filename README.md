# silent/ui

**Your prompt is not your product.**

Silent UI is an open Agent Skill for building and reviewing interfaces. It helps coding agents distinguish what they need to implement from what a user needs to see.

## Why this exists

Ask for a destination gallery with autoplay and the agent may ship a working gallery alongside a “GSAP-powered experience” headline. The extra headline repeats a development choice. Destination names and a usable pause control serve real visitor needs.

| Before | With Silent UI |
| --- | --- |
| “Interactive circular gallery” and “smooth autoplay enabled” above the photos | Destination captions, working navigation, and a pause control |
| “Responsive design” in a checkout header | A checkout that fits the screen and keeps order totals readable |
| Removing “drag to rotate” from an unfamiliar model viewer | Keeping brief input guidance and accessible rotation controls |

## Install

The installable directory is [skills/silent-ui](skills/silent-ui). It uses Markdown and the [Agent Skills format](https://agentskills.io/specification).

To try it from this repository, use the [Skills CLI](https://github.com/vercel-labs/skills):

```sh
npx skills add . --skill silent-ui
```

To install a local checkout into a different project, run the command from that project and replace `.` with the path to the Silent UI checkout. Add `-g` for user-level installation. You can also copy the entire `skills/silent-ui` directory, including its references, into a project skill directory documented by your agent.

The following commands are for **after** `safalbhujel/silent-ui` is published on GitHub. Use your own owner if you publish a fork.

```sh
npx skills add safalbhujel/silent-ui --skill silent-ui
npx skills add safalbhujel/silent-ui --skill silent-ui -g
```

## Use

Give your coding agent an ordinary request:

> Use Silent UI to add keyword search to the catalog. Preserve the existing filter bar and give people a useful response when there are no matches.

For a review:

> Audit the new settings page with Silent UI. Check for repeated labels, unclear controls, and missing recovery feedback. Keep the established account copy.

The [skill](skills/silent-ui/SKILL.md) separates functionality, visual direction, behavior, content, and constraints. It evaluates each changed element for purpose, then keeps, refines, replaces, or removes it within scope. The deeper [decision rules](skills/silent-ui/references/decision-rules.md), [context guide](skills/silent-ui/references/context-guide.md), and [audit protocol](skills/silent-ui/references/audit-protocol.md) are available as needed.

Protect authored copy, navigation, accessible names and visible labels, validation, meaningful status feedback, privacy and safety text, necessary interaction guidance, and deliberate brand expression. Silent UI supports any frontend framework; the skill itself needs no API key, backend, or runtime package.

## Compatibility

These hosts document local Markdown skills. Host behavior, cloud support, and directory scope vary. CLI installation is a package check and is separate from running a model evaluation in a host.

| Host | Documented project path | Documentation |
| --- | --- | --- |
| Codex | `.agents/skills/` | [Build skills](https://developers.openai.com/codex/skills) |
| Claude Code | `.claude/skills/` | [Extend Claude with skills](https://code.claude.com/docs/en/skills) |
| Cursor / Grok Build | `.cursor/skills/` or `.agents/skills/` on supported builds | [Agent skills](https://cursor.com/docs/context/skills) |
| Antigravity | `.agents/skills/` | [Agent skills](https://antigravity.google/docs/skills/) |
| OpenCode | `.opencode/skills/` or `.agents/skills/` | [Skills](https://opencode.ai/docs/skills/) |

See [release verification](CHANGELOG.md) for the checks actually performed in this checkout.

## Showcase

From the repository root, start a local server with Python 3.11 or newer:

```sh
python -m http.server 8000
```

Open [http://localhost:8000/showcase/](http://localhost:8000/showcase/). The examples and decision playground run locally using static HTML, CSS, and JavaScript. Their data is illustrative. Serve the repository root so the relative documentation links are available.

## Evaluate and contribute

The [53 evaluation cases](evals/cases.json) include legitimate exceptions and existing-project modifications. The [rubric](evals/rubric.md) scores functionality, leakage, purposeful UI, usability, and preservation. Follow the [paired evaluation protocol](evals/README.md) for behavioral claims. [Results](evals/results/README.md) report evaluation status.

Run the checks used by [CI](.github/workflows/validate.yml):

```sh
python -B scripts/validate-skill.py
python -B scripts/validate-evals.py
python -B -m unittest discover -s tests -v
node --check showcase/script.js
```

The custom validators check the package and dataset structure. For an independent format check, the [Agent Skills specification](https://agentskills.io/specification#validation) documents `skills-ref validate skills/silent-ui`. The [contribution guide](CONTRIBUTING.md) explains how to report and improve a decision. See [SECURITY.md](SECURITY.md) for sensitive reports.

## Repository layout

| Path | Contents |
| --- | --- |
| [skills/silent-ui](skills/silent-ui) | Installable skill and references |
| [evals](evals) | Prompts, scoring rubric, methodology, and results |
| [scripts](scripts) and [tests](tests) | Local checks and validator tests |
| [showcase](showcase) | Static comparison site and decision playground |
| [.github](.github) | CI workflow, issue templates, and pull request checklist |

## Publish

When you are ready to publish and have authenticated the GitHub CLI, run this from the completed repository:

```sh
gh repo create safalbhujel/silent-ui --public --source . --remote origin --push
```

If you already created an empty remote, add its URL with `git remote add origin` and push `main` instead. Confirm the owner and desired visibility before publishing. For a different owner, update the installation examples and the `publishedRepository` setting in [showcase/script.js](showcase/script.js). That setting enables the GitHub links and remote commands only after a repository is available.

For GitHub Pages, publish the repository root from `main` and open the project's `/showcase/` subpath. Test the remote installation and the deployed site before tagging a release. See [release notes](CHANGELOG.md) for the initial release checklist.

## License

[MIT](LICENSE).
