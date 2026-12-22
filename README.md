# Agent skills

Three independent skills for designing interfaces and keeping repository guidance useful. Install just the skills you need.

[Codex](#try-it-in-codex) · [Claude Code CLI and Desktop](#claude-code-cli-and-desktop) · [Claude Chat and Cowork](#claude-chat-and-cowork) · [Updates](#update-installed-skills)

| Skill | When to use it |
| --- | --- |
| [smart-design](skills/smart-design/SKILL.md) | Design or review desktop, web, and mobile interfaces. Match the layout and visual direction to the task. Check accessibility and feedback. Includes guides to [composition and typography](skills/smart-design/references/composition-and-typography.md), [colour and contrast](skills/smart-design/references/colour-and-perception.md), and [motion and interaction](skills/smart-design/references/motion-and-interaction.md). |
| [agents-md-init](skills/agents-md-init/SKILL.md) | Create an initial `AGENTS.md` or reorganise an existing one around the actual repository. |
| [repo-memory](skills/repo-memory/SKILL.md) | Keep project conventions, setup guidance, and links accurate as the code changes. Separate shared guidance from private notes. |

The [smart-design priority guide](skills/smart-design/SKILL.md#how-to-prioritise) uses four levels. Fix **P0** barriers first. Include **P1** craftsmanship and feedback in every design pass. Use **P2** to solve specific problems, such as repeated data entry. Add **P3** extras such as saved views when the benefit justifies the effort and complexity.

The second design pass checks the main task at representative screen sizes. [Inspect a component](skills/smart-design/references/composition-and-typography.md#review-a-component) on its own and in context. Compare a redesign with the original to see which details are worth keeping. Check that people can scan the copy, spot differences without relying on colour and find the next action.

[Design for delight](skills/smart-design/SKILL.md#design-for-delight) asks what feels distinctive on first use and satisfying on repeat. A dashboard might respond to a filter with a fluid chart update. A portfolio might let the pointer change the light across an illustration.

Watch the default experience in motion. [Follow one item](skills/smart-design/references/motion-and-interaction.md#follow-a-change) through an update and a correction. Join an [automatic showcase](skills/smart-design/references/motion-and-interaction.md#automatic-playback) midway and check the loop. The [interaction patterns guide](skills/smart-design/references/interaction-patterns.md) covers controls, lists and transitions.

## Install with the Skills CLI

For Codex and Claude Code, use [Node.js with npm](https://nodejs.org/) and Git. Run the [Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) in your project directory. Each skill includes its references and needs no build step.

Preview the available skills without installing them.

```sh
npx skills add JudeVajira/skills --list
```

Choose a command to install one skill in the current project.

```sh
npx skills add JudeVajira/skills --skill smart-design
npx skills add JudeVajira/skills --skill agents-md-init
npx skills add JudeVajira/skills --skill repo-memory
```

For repository setup and ongoing maintenance, install the two companion skills together. Use `agents-md-init` for the initial structure and `repo-memory` to keep it current.

```sh
npx skills add JudeVajira/skills --skill agents-md-init repo-memory
```

## Try it in Codex

To make all three skills available across projects, run this command in your terminal. Omit `-g` for the current project only.

```sh
npx skills add JudeVajira/skills --skill smart-design agents-md-init repo-memory -a codex -g
```

In Codex, type `$` to select a skill and describe your task.

- `$smart-design Review this inventory screen. Which fields should staff be able to compare without scrolling? Keep it readable on a phone.`
- `$smart-design Keep this gallery lively. Show me how it starts, how the caption settles and how I can pause and resume it on a phone.`
- `$smart-design Polish the first visit and everyday navigation. Try switching tabs quickly, then leave the screen alone while you read.`
- `$smart-design Review this capacity meter on first load, when usage changes and when it crosses the alert threshold.`
- `$smart-design Review the checkout on a phone. What happens if I tap Pay twice during a slow connection?`
- `$agents-md-init Inspect this repository and create a concise AGENTS.md. Link to existing setup instructions.`
- `$repo-memory Check the project guidance against the new test commands. Fix stale instructions and keep private notes local.`

## Claude Code CLI and Desktop

One install covers the Claude Code CLI and [local sessions in Claude Desktop’s Code tab](https://code.claude.com/docs/en/desktop#use-skills). Run this in your terminal to install all three skills across projects.

```sh
npx skills add JudeVajira/skills --skill smart-design agents-md-init repo-memory -a claude-code -g
```

To install a single skill, keep only its name after `--skill`. Omit `-g` for the current project only. To install for both Codex and Claude Code, use `-a codex claude-code`.

- **CLI** — Run `claude` in your project directory.
- **Desktop** — Open **Code**, choose your project folder and select **Local** in the **Runs on** menu.

Type `/` in the Claude prompt to find a skill. If a new skill is missing, run [`/reload-skills`](https://code.claude.com/docs/en/skills) in Claude Code.

- `/smart-design Review the checkout on desktop and mobile. Can I still see the total when the keyboard opens?`
- `/smart-design Give this portfolio a memorable first impression. Try a subtle response to pointer movement and check how it feels on a phone.`
- `/agents-md-init Inspect this repository and create a concise AGENTS.md with setup and test commands.`
- `/repo-memory Compare the project guidance with the current build scripts and correct stale commands.`

If `CLAUDE.md` and `AGENTS.md` are in the same folder, add `@AGENTS.md` on its own line in `CLAUDE.md` to [share instructions between the two tools](https://code.claude.com/docs/en/memory).

## Claude Chat and Cowork

Chat and Cowork use skills enabled on your Claude account. You can set these up without Node.js or Git.

1. [Download this repository](https://github.com/JudeVajira/skills/archive/refs/heads/main.zip) and extract it.
2. Open the `skills` directory. Zip each skill folder you want separately. For example, `smart-design.zip` should contain `smart-design/SKILL.md` and `smart-design/references/`.
3. In [Claude Plugins](https://claude.ai/plugins), choose **Add → Upload plugin** and select the ZIP. If you see **Customize** instead, use **Customize → Skills → + → Create skill → Upload a skill**. [Anthropic’s upload guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude) covers both menus.
4. Enable the skill and start a new conversation. Attach a screenshot and try `Use smart-design to review this screen. What would make the next action easier to find?`

For repository tasks, give Claude access to the relevant files. Use a local Code session if you want Claude to edit your checkout directly.

## Update installed skills

Check for updates, then update only the global installs from this repository.

```sh
npx skills check -g --source JudeVajira/skills
npx skills update -g --source JudeVajira/skills
```

For project installs, run these commands from the project directory with `-p` in place of `-g`. For Chat and Cowork, upload a fresh ZIP when the skill changes.

## Validate a local copy

Clone the repository and run the checks from its root. [uv](https://docs.astral.sh/uv/) manages the validator's Python dependencies. You only need it to run the checks.

```sh
git clone https://github.com/JudeVajira/skills.git
cd skills
uv run scripts/validate.py
npx skills add ./ --list
```

The validator checks skill metadata, local links, and common privacy risks in the skill Markdown files. Review all content for personal or confidential details before publishing. Automated checks cannot recognise every private project name.

## Licence

[Apache License 2.0](LICENSE) · [Attribution](NOTICE)
