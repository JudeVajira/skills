# Agent skills · Experimental coding skills

This branch adds two experimental skills, `smart-code` and `smart-code-review`. Use the commands below to try them. The [main branch](https://github.com/JudeVajira/skills/tree/main) has the three released skills.

[Codex](#try-it-in-codex) · [Claude Code CLI and Desktop](#claude-code-cli-and-desktop) · [Claude Chat and Cowork](#claude-chat-and-cowork) · [Updates](#update-installed-skills)

| Skill | When to use it |
| --- | --- |
| [smart-code](skills/smart-code/SKILL.md) | Build a feature, fix a bug or [simplify existing code](skills/smart-code/references/evolving-code.md) in small steps. [Check the whole operation](skills/smart-code/references/simplifying-systems.md) and isolate [dependencies that may change](skills/smart-code/references/boundaries.md). |
| [smart-code-review](skills/smart-code-review/SKILL.md) | Review a patch or module without editing it. Trace [concrete failure cases](skills/smart-code-review/references/review-probes.md), rank findings by impact and separate fixes from optional cleanup. |
| [smart-design](skills/smart-design/SKILL.md) | Design or review desktop, web, and mobile interfaces. Match the layout and visual direction to the task. Check accessibility and feedback. Includes guides to [composition and typography](skills/smart-design/references/composition-and-typography.md), [colour and contrast](skills/smart-design/references/colour-and-perception.md), and [motion and interaction](skills/smart-design/references/motion-and-interaction.md). |
| [agents-md-init](skills/agents-md-init/SKILL.md) | Create an initial `AGENTS.md` or reorganise an existing one around the actual repository. |
| [repo-memory](skills/repo-memory/SKILL.md) | Keep project conventions, setup guidance, and links accurate as the code changes. Separate shared guidance from private notes. |

In `smart-code` and `smart-design`, check P0 first. Apply P1 where it improves the task. Consider P2 when the benefit justifies the effort and complexity.

`smart-code` follows the repository's language and conventions. Its [short examples](skills/smart-code/references/stack-examples.md) cover Python with Flask and FastAPI, JavaScript with Express, TypeScript with React Native, Rust with Tauri and C# with ASP.NET Core. Use the same approach with other stacks. For a large refactor, agree on the scope and review points. The skill can then work through the approved changes in small, tested steps.

`smart-code-review` works on its own. For an independent second opinion, open a fresh session and give it the change, the intended behaviour and the base revision.

The second design pass checks the layout and main task at representative screen sizes. Can people skim the copy, spot differences without relying on colour and find the next action? Inspect text and icon alignment at actual display size and with larger text.

Watch the default experience in motion. A heading can slide in and settle for reading. An [automatic carousel](skills/smart-design/references/motion-and-interaction.md#automatic-playback) can advance on its own with a visible pause control. The [interaction patterns guide](skills/smart-design/references/interaction-patterns.md) covers controls, lists and transitions.

## Install with the Skills CLI

For Codex and Claude Code, use [Node.js with npm](https://nodejs.org/) and Git. Run the [Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) in your project directory. Each skill includes its references and needs no build step.

Preview the available skills without installing them.

```sh
npx skills add "JudeVajira/skills#experiment/smart-code" --list
```

Choose a command to install one skill in the current project.

```sh
npx skills add "JudeVajira/skills#experiment/smart-code" --skill smart-code
npx skills add "JudeVajira/skills#experiment/smart-code" --skill smart-code-review
npx skills add JudeVajira/skills --skill smart-design
npx skills add JudeVajira/skills --skill agents-md-init
npx skills add JudeVajira/skills --skill repo-memory
```

To install a pair, list both names after `--skill`. Choose the first command for implementation and review or the second for repository setup and ongoing maintenance.

```sh
npx skills add "JudeVajira/skills#experiment/smart-code" --skill smart-code smart-code-review
npx skills add JudeVajira/skills --skill agents-md-init repo-memory
```

## Try it in Codex

To make all five skills available across projects, install the released skills first and then the experimental pair. Omit `-g` for the current project only.

```sh
npx skills add JudeVajira/skills --skill smart-design agents-md-init repo-memory -a codex -g
npx skills add "JudeVajira/skills#experiment/smart-code" --skill smart-code smart-code-review -a codex -g
```

In Codex, type `$` to select a skill and describe your task.

- `$smart-code Add a shipping quote endpoint. Keep carrier details behind a small boundary and test the route when a quote is unavailable.`
- `$smart-code Simplify the invoice calculation in this long handler. Preserve rounding, existing clients and the order of writes. Ask before changing shared contracts.`
- `$smart-code Find out why this report is slow. Compare a local fix with removing repeated work across the request. Check that the data stays fresh.`
- `$smart-code-review Review this branch against main. Check older clients and retry behaviour. Give me the evidence for each finding. Leave files unchanged.`
- `$smart-design Review this inventory screen. Which fields should staff be able to compare without scrolling? Keep it readable on a phone.`
- `$smart-design Keep this gallery lively. Show me how it starts, how the caption settles and how I can pause and resume it on a phone.`
- `$smart-design Review this capacity meter on first load, when usage changes and when it crosses the alert threshold.`
- `$smart-design Review the checkout on a phone. What happens if I tap Pay twice during a slow connection?`
- `$agents-md-init Inspect this repository and create a concise AGENTS.md. Link to existing setup instructions.`
- `$repo-memory Check the project guidance against the new test commands. Fix stale instructions and keep private notes local.`

## Claude Code CLI and Desktop

One install covers the Claude Code CLI and [local sessions in Claude Desktop’s Code tab](https://code.claude.com/docs/en/desktop#use-skills). Run both commands in your terminal to install all five skills across projects.

```sh
npx skills add JudeVajira/skills --skill smart-design agents-md-init repo-memory -a claude-code -g
npx skills add "JudeVajira/skills#experiment/smart-code" --skill smart-code smart-code-review -a claude-code -g
```

To install a single skill, keep only its name after `--skill`. Omit `-g` for the current project only. To install for both Codex and Claude Code, use `-a codex claude-code`.

- **CLI** — Run `claude` in your project directory.
- **Desktop** — Open **Code**, choose your project folder and select **Local** in the **Runs on** menu.

Type `/` in the Claude prompt to find a skill. If a new skill is missing, run [`/reload-skills`](https://code.claude.com/docs/en/skills) in Claude Code.

- `/smart-code Fix the import failure. Give the private variables domain names and preserve the file format. Show me the checks you ran.`
- `/smart-code-review Review the local changes for missed cancellation and duplicate writes. Include a regression check for each issue.`
- `/smart-design Review the checkout on desktop and mobile. Can I still see the total when the keyboard opens?`
- `/agents-md-init Inspect this repository and create a concise AGENTS.md with setup and test commands.`
- `/repo-memory Compare the project guidance with the current build scripts and correct stale commands.`

If `CLAUDE.md` and `AGENTS.md` are in the same folder, add `@AGENTS.md` on its own line in `CLAUDE.md` to [share instructions between the two tools](https://code.claude.com/docs/en/memory).

## Claude Chat and Cowork

Chat and Cowork use skills enabled on your Claude account. You can set these up without Node.js or Git.

1. [Download this experimental branch](https://github.com/JudeVajira/skills/archive/refs/heads/experiment/smart-code.zip) and extract it.
2. Open the `skills` directory. Zip each skill folder you want separately. For example, `smart-design.zip` should contain `smart-design/SKILL.md` and `smart-design/references/`.
3. In [Claude Plugins](https://claude.ai/plugins), choose **Add → Upload plugin** and select the ZIP. If you see **Customize** instead, use **Customize → Skills → + → Create skill → Upload a skill**. [Anthropic’s upload guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude) covers both menus.
4. Enable the skill and start a new conversation. Attach a screenshot and try `Use smart-design to review this screen. What would make the next action easier to find?`

For repository tasks, give Claude access to the relevant files. Use a local Code session if you want Claude to edit your checkout directly.

## Update installed skills

For an experimental skill, repeat the install command with the same branch and scope. For released skills installed from the default branch, check and update the global installs with these commands.

```sh
npx skills check -g --source JudeVajira/skills
npx skills update -g --source JudeVajira/skills
```

For project installs, run these commands from the project directory with `-p` in place of `-g`. For Chat and Cowork, upload a fresh ZIP when the skill changes.

## Validate a local copy

Clone the repository and run the checks from its root. [uv](https://docs.astral.sh/uv/) manages the validator's Python dependencies. You only need it to run the checks.

```sh
git clone --branch experiment/smart-code https://github.com/JudeVajira/skills.git
cd skills
uv run scripts/validate.py
npx skills add ./ --list
```

The validator checks skill metadata, local links, and common privacy risks in the skill Markdown files. Review all content for personal or confidential details before publishing. Automated checks cannot recognise every private project name.

## Licence

[Apache License 2.0](LICENSE) · [Attribution](NOTICE)
