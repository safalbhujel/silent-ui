# Changelog

## 1.0.0 release candidate

- Added a portable Agent Skill for deciding which interface elements to keep, refine, replace, or remove.
- Added context guidance, 53 anti-patterns, 34 worked examples, and an audit checklist.
- Added 53 evaluation cases, a 100-point rubric, a paired evaluation protocol, and validator unit tests.
- Added the static showcase with six interactive comparisons, ten decision scenarios, and local installation commands.

### Local verification

- The Agent Skills `skills-ref` reference validator and the project package validator accepted the skill. Both copies of the MIT license match.
- Skills CLI 1.12.2 discovered one skill and installed it into a disposable project for Codex, Claude Code, Cursor, Antigravity, and OpenCode. The installer placed the standalone package in the documented project skill locations. Each installed copy contained the entrypoint, license, and five references. Runtime behavior inside the host agents is pending evaluation.
- All 14 validator unit tests passed. The dataset, workflow syntax, local documentation links, HTML, JavaScript, and project-subpath asset references passed local checks.
- Desktop, tablet, and mobile Chromium checks exercised the comparisons, gallery drag and touch gestures, keyboard operation, decisions, theme changes, reduced motion, clipboard commands and fallback, and local links. Automated axe checks reported zero violations on the scanned light, dark, and mobile views. These checks cover selected browser states.

### Before a stable release

Confirm the public owner and repository URL, run the hosted workflow, and verify installation from GitHub. If publishing the showcase, verify it under the GitHub Pages subpath. Paired behavioral scores remain pending until someone runs and records the protocol.
