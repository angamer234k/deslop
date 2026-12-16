# deslop

> Make your AI generated websites/content feel less like slop.

Slop is what AI-generated output looks like when it defaults: the same purple gradients, the same Inter on white, the same three-column feature cards, the same emoji-bulleted copy. Individually fine choices; together, a recognizable tell.

DeSlop is a set of **guidelines** AI agents (and humans) can read and apply when generating HTML, CSS, and JavaScript. They are deliberately not hard rules — they're defaults with reasons, plus permission to break them when the reason doesn't apply.

## How to use it

If you're an AI agent (or setting up an agent), point it at [AGENTS.md](AGENTS.md). That's the entry point and explains how to apply the guidelines.

If you're a human reviewing AI output, start with [guidelines/checklist.md](guidelines/checklist.md).

## Structure

- [AGENTS.md](AGENTS.md) — entry point for agents: how to read and apply these guidelines
- `guidelines/principles.md` — the core ideas everything else follows from
- `guidelines/color.md` — palettes, gradients, dark mode
- `guidelines/typography.md` — font choices, scale, line length
- `guidelines/layout.md` — page structure, cards, spacing, responsiveness
- `guidelines/copy.md` — headings, body text, the tells in AI-written prose
- `guidelines/motion.md` — animation, transitions, hover states
- `guidelines/checklist.md` — quick pass for reviewing generated output
- `guidelines/compact.md` — terse one-page version of the guidelines, for agents on tight context budgets
- `guidelines/rules.json` — machine-readable distillation of the guidelines for tooling
- [`tokens/`](tokens/) — a starting-point design token set (CSS + JSON) encoding these guidelines as concrete values

## Status

Early. The guidelines are the foundation; design tokens, examples, and tooling may grow out of them later.
