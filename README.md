# Agent skills

Three independent skills for designing interfaces and keeping repository guidance useful. Install just the skills you need.

| Skill | When to use it |
| --- | --- |
| [smart-design](skills/smart-design/SKILL.md) | Design or review desktop, web, and mobile interfaces. Match the layout and visual direction to the task. Check accessibility and feedback. Includes guides to [composition and typography](skills/smart-design/references/composition-and-typography.md), [colour and contrast](skills/smart-design/references/colour-and-perception.md), and [motion and interaction](skills/smart-design/references/motion-and-interaction.md). |
| [agents-md-init](skills/agents-md-init/SKILL.md) | Create an initial `AGENTS.md` or reorganise an existing one around the actual repository. |
| [repo-memory](skills/repo-memory/SKILL.md) | Keep project conventions, setup guidance, and links accurate as the code changes. Separate shared guidance from private notes. |

In `smart-design`, check P0 first. Apply P1 where it improves the task. Consider P2 when the benefit justifies the effort and complexity. The second design pass covers the layout and main task at representative screen sizes. For interactive screens, it also checks transitions, rapid input and reduced motion.

The [interaction patterns guide](skills/smart-design/references/interaction-patterns.md) gives 17 examples for controls, lists and transitions. Choose the ones that help users follow an action, such as seeing where a removed row returns after Undo.

## Install

Use [Node.js with npm](https://nodejs.org/) and Git. Run the [Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) from the project where you want to use the skill.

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

To make all three available to Codex across projects, run this command instead.

```sh
npx skills add JudeVajira/skills --skill smart-design agents-md-init repo-memory -a codex -g
```

Omit `-g` for project scope. Each skill includes its own references and needs no build step.

## Try it in Codex

- `$smart-design Review this inventory screen. Which fields should staff be able to compare without scrolling? Keep it readable on a phone.`
- `$smart-design Make filtering this list feel responsive. Check what happens when I change filters quickly or turn on reduced motion.`
- `$smart-design Review this capacity meter on first load, when usage changes and when it crosses the alert threshold.`
- `$smart-design Review the checkout on a phone. What happens if I tap Pay twice during a slow connection?`
- `$agents-md-init Inspect this repository and create a concise AGENTS.md. Link to existing setup instructions.`
- `$repo-memory Check the project guidance against the new test commands. Fix stale instructions and keep private notes local.`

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
