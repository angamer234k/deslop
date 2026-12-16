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

## Status

Early-stage scaffold. The guidelines, compact cheat sheet, palette derivation workflow, design tokens (light/dark, with generated platform adapters), and machine-readable rules are in place. The library holds reviewed reference entries for external token collections; no third-party files are bundled.
