---
type: research
title: Skill packaging, discovery, and design workflows
description: Sources for SKILL.md metadata, Codex and Claude installation, optional companion skills, smart-design comparisons, UX principles and motion.
scope: skills/
status: active
especially_when:
  - A skill is missing from the CLI list.
  - Distinguishing Claude Code local installs from Claude account uploads.
  - A reference works in a clone but fails after a single-skill installation.
  - Distinguishing frequent input from background motion and first-use moments.
  - Reviewing how design skills choose a layout for a specific product.
  - Checking named UX principles, response times or animation techniques.
tags: [agent-skills, npx, CLI, discovery, references, smart-design, art-direction, motion, latency]
---

# Skill packaging, discovery, and design workflows

Keep each skill usable by itself. Name optional companions in the instructions and document the combined installation in the README.

## Citations

| Source | Why it matters | Last checked (UTC) |
| --- | --- | --- |
| [Agent Skills specification](https://agentskills.io/specification) | Directory names, frontmatter, and bundled references. | 2026-12-18 07:43 |
| [Skills CLI discovery](https://github.com/vercel-labs/skills/blob/main/docs/creating-skills.md) | The CLI searches the repository's `skills/` directory. | 2026-12-18 07:43 |
| [Skills CLI commands](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) | Select skills and agents, preview with `--list`, and limit updates with `--source`. | 2026-12-19 13:23 |
| [Claude Desktop](https://code.claude.com/docs/en/desktop#use-skills) | The Code tab uses local Claude Code skills when the session runs locally. | 2026-12-19 13:23 |
| [Claude Code skills](https://code.claude.com/docs/en/skills) | Slash commands, reloading skills, and which skills Cowork and cloud sessions load. | 2026-12-19 13:23 |
| [Claude project instructions](https://code.claude.com/docs/en/memory) | How `CLAUDE.md` and `AGENTS.md` interact and when an explicit import helps. | 2026-12-19 13:23 |
| [Upload skills to Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) | ZIP structure and account upload menus for Chat and Cowork. | 2026-12-19 13:23 |
| [Cursor pstack](https://github.com/cursor/plugins/blob/main/pstack/skills/ketchup-video/SKILL.md) | A sibling link assumes the companion is present in the plugin. | 2026-12-18 07:47 |
| [Addy Osmani's shared references](https://github.com/addyosmani/agent-skills/blob/main/scripts/sync-shared-references.js) | A pattern for distributing mandatory references with multiple skills. | 2026-12-18 07:47 |
| [Matt Pocock's setup guidance](https://github.com/mattpocock/skills/blob/main/skills/engineering/implement-spec/SKILL.md) | A skill can direct users to a named companion for setup. | 2026-12-18 07:47 |
| [Taste Skill 2.6](https://github.com/Leonxlnx/taste-skill/blob/bada7b70eb0c0f0d59ebfeac5c3022d54646b0eb/skills/taste-skill/SKILL.md) | Separates dashboard tasks from public sites, selects a visual direction from the brief, and checks the result in a browser. | 2026-12-18 10:03 |
| [Taste workspaces](https://github.com/Leonxlnx/taste-skill/blob/bada7b70eb0c0f0d59ebfeac5c3022d54646b0eb/skills/taste-skill/subskills/workspace/SKILL.md) and [operations](https://github.com/Leonxlnx/taste-skill/blob/bada7b70eb0c0f0d59ebfeac5c3022d54646b0eb/skills/taste-skill/subskills/operations/SKILL.md) | Editor and workflow guidance covers draft visibility, rejected saves, and returning keyboard focus. | 2026-12-18 10:03 |
| [Doherty threshold](https://lawsofux.com/doherty-threshold/) | Use roughly 400 ms as a cue to investigate gaps in feedback. Acknowledge input immediately. | 2026-12-19 05:12 |
| [Miller’s law](https://lawsofux.com/millers-law/) | Group information by meaning. Avoid fixed limits on menu or group size. | 2026-12-19 05:12 |
| [Jakob’s law](https://lawsofux.com/jakobs-law/) | Familiar products shape expectations about workflows and controls. | 2026-12-19 05:12 |
| [Postel’s law](https://lawsofux.com/postels-law/) | Accept equivalent input formats and clarify ambiguous values. | 2026-12-19 05:12 |
| [Principles of Traditional Animation Applied to 3D Computer Animation](https://philipclaude.github.io/csci461f25/papers/Lasseter_1987_Principles_of_traditional_animation.pdf) | Animation vocabulary for staging, easing and secondary movement. Adapt it to responsive controls and direct manipulation. | 2026-12-19 05:12 |
| [Lottie for Web](https://github.com/airbnb/lottie-web) and [animation markers](https://github.com/airbnb/lottie-web/wiki/Markers) | Named segments can connect an illustration to real task states. A still frame can preserve the same cue with reduced motion. | 2026-12-19 17:11 |
| [WAI carousel pattern](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/) and [example](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/examples/carousel-1-prev-next/) | Test automatic advance, a reachable rotation control, keyboard stop, hover pause and slide announcements. | 2026-12-21 16:58 |
| [Pause, Stop, Hide](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html) and [motion preference](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion) | Give people control over ongoing movement. Check the default experience and the requested alternative separately. | 2026-12-21 16:58 |
| [Emotional design](https://jnd.org/emotional-design-people-and-things/) and [Three Pillars of User Delight](https://www.nngroup.com/articles/pillars-user-delight/) | Separate first impressions, the experience of using the product and what stays with people afterwards. | 2026-12-21 18:14 |
| [Google’s expressive design research](https://design.google/library/expressive-material-design-google-research) | Evaluate colour, shape, scale and movement together. The studies cover a design system and cannot isolate the effect of motion alone. | 2026-12-21 18:14 |
| [Carbon motion](https://www.carbondesignsystem.com/building-blocks/foundations/motion/overview) | Use productive motion for routine tasks and expressive motion to give selected moments character. | 2026-12-21 18:14 |
| [Measuring the user experience of data visualization](https://essay.utwente.nl/77564/) | This chart study illustrates why animation preference and measured usability deserve separate checks. | 2026-12-21 18:14 |
| [Motion hover example](https://motion.dev/examples/react-bobble-hover) | Tune a visual response to pointer speed. Check repeated passes over neighbouring controls. | 2026-12-21 18:14 |
| [Animation opportunity review](https://github.com/emilkowalski/skills/blob/main/skills/find-animation-opportunities/SKILL.md) | Look for missing feedback, abrupt entrances and lost context. In this collection, use frequency to tune responses and test them during rapid input. | 2026-12-22 03:48 |
| [Object constancy](https://bost.ocks.org/mike/constancy/) | Follow the same item through a reorder or update. Check that the transition preserves its identity. | 2026-12-22 03:49 |
| [Operational transparency](https://hbr.org/2019/03/operational-transparency) | Consider which parts of a process people need to see to understand the work done on their behalf. | 2026-12-22 03:48 |
