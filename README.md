# DeSlop

> Make AI-generated software feel intentionally designed.

DeSlop is practical design guidance, a curated reference library, and future tooling for AI agents and humans building software. Its principles are platform-agnostic; implementations must remain native to each platform.

![deslop token palette — light and dark themes](tokens/palette.svg)

## Start here
- AI agents: [AGENTS.md](AGENTS.md)
- Humans: [review checklist](guidelines/checklist.md)
- Research: [design library](library/README.md) and [catalog](library/index.md)
- Platform guidance: [platforms/](platforms/README.md)
- Contributions: [CONTRIBUTING.md](CONTRIBUTING.md)

## Get started

Point your AI agent at this repository. Copy the prompt below and send it to any agent (before or alongside your actual request):

```text
Read AGENTS.md from https://github.com/angamer234k/deslop and follow it when
you generate HTML, CSS, JavaScript, or UI copy for me. If your context is
tight, read guidelines/compact.md instead of the individual guideline files,
and start from tokens/deslop-tokens.compact.css — keep its role structure,
adjust its values to my project. Treat the guidance as defaults with reasons,
not hard rules. My explicit requirements and any existing design system in my
project always take precedence.
```

What the agent will do: read the entry-point guidance, apply the anti-slop defaults (color, typography, layout, copy, motion), start from the token set where you haven't made a choice, and self-review against the checklist. If your agent can't fetch URLs, paste the contents of `AGENTS.md` (or `guidelines/compact.md` for a shorter version) into the same message.

## Core principles
1. Make deliberate decisions instead of accepting generic defaults.
2. Respect platform-native conventions.
3. **One primary visual authority per project. Do not mix token systems.**
4. Attribute upstream work and review licenses before copying it.
5. Guidelines never override explicit user requirements.

## Repository map
- guidelines/ — shared design principles and quality guidance:
  - `principles.md`, `color.md`, `typography.md`, `layout.md`, `copy.md`, `motion.md`, `checklist.md` — the core guidelines
  - `design-integrity.md` — one primary visual authority per project
  - `compact.md` — terse one-page version, for agents on tight context budgets
  - `rules.json` — machine-readable distillation of the guidelines for tooling
- library/designs/systems/ — design-system references.
- library/designs/tokens/ — standalone token collections.
- tokens/ — DeSlop's starting-point token set (annotated CSS, minified CSS, JSON), encoding the guidelines as concrete values.
- platforms/ — language and framework guidance.
- tools/ — future scanners, validators, and generators.
- scripts/ — repository maintenance.

## CLI

A small Python CLI is available in [`cli/`](cli/README.md). Install it with `python -m pip install -e ./cli`, then use `deslop init`, `deslop audit`, or `deslop tokens generate`. The audit is a heuristic source-marker check, not a visual-design certification.

## Status

Early-stage scaffold. The guidelines, compact cheat sheet, palette derivation workflow, design tokens (light/dark, with generated platform adapters), and machine-readable rules are in place. The library holds reviewed reference entries for external token collections; no third-party files are bundled.
