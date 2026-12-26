# Changelog

## v1.0.0-rc.1

- Added a portable Agent Skill for deciding which interface elements to keep, refine, replace, or remove.
- Added context guidance, 53 patterns and exceptions, four worked examples, and an audit checklist.
- Added 53 evaluation cases, a 100-point rubric, a paired evaluation protocol, and validator unit tests.
- Added the static showcase with six interactive comparisons, ten decision scenarios, and project and user installation commands.
- Fixed crop sizing, keyboard focus order, gallery gesture handling, accessible chart summaries, and the manual clipboard fallback.
- Added a theme-aware README banner, original animated assets, and comparison captures from the showcase.
- Recorded an initial ten-case [paired behavioral evaluation](evals/paired-evaluation.md) and added checks for action wording, completed states, and text contrast to the skill.

### Local verification

- The Agent Skills reference validator and both project validators passed. All 18 unit tests passed. The two MIT license copies match. The 53 evaluation cases were reviewed for prompt and grading consistency.
- Skills CLI 1.12.2 discovered one skill. Project installation for Codex, Claude Code, Cursor, Antigravity, and OpenCode and an isolated global Codex installation reproduced all seven package files.
- Chromium, Firefox, and WebKit exercised the showcase at desktop and mobile widths. The Chromium run also covered touch swipes and vertical scrolling, clipboard access and fallback, and behavior with JavaScript disabled. Automated axe checks found zero violations in the scanned Chromium states.
- Local checks covered documentation links, HTML, JavaScript, the GitHub Actions workflow, and secret scanning. Gitleaks found no matches in the working tree or Git history.

### Before a stable release

Broader behavioral coverage and manual assistive-technology testing are pending.
