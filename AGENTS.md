# AGENTS.md

Guidance for AI agents generating web content (HTML, CSS, JS) and copy. Read this first; the detailed guidelines live in [`guidelines/`](guidelines/).

## What this is

A set of **guidelines, not rules**. Each one names a common default, why that default reads as AI slop when it appears everywhere, and what to do instead. They are heuristics for avoiding a recognizable, generic look — not a style guide you must obey.

## How to apply them

1. **Read the relevant guideline before you generate, not after.** Pick the files matching what you're about to write: a landing page touches color, typography, layout, copy, and motion.
2. **Follow the default unless you have a reason not to.** The guidelines describe what usually works. If the user, the brand, or the context calls for something else, do that instead — that's the point of guidelines.
3. **Vary deliberately, not randomly.** The failure mode is sameness across projects. The fix is making a considered choice each time — not shuffling tokens for the sake of it.
4. **Match the user's actual requirements first.** If a user asks for a purple gradient, give them a purple gradient. DeSlop applies when you're choosing on their behalf.
5. **When you deviate meaningfully from a default, you don't need to announce it** — but be ready to explain the choice if asked.

## Reading order

- [`guidelines/compact.md`](guidelines/compact.md) — tight on context? Read this instead of the individual files.
- [`guidelines/rules.json`](guidelines/rules.json) — machine-readable distillation for programmatic consumption (linters, codegen, rule checks); prose files remain authoritative.
- [`guidelines/principles.md`](guidelines/principles.md) — always; the rest follows from these
- [`guidelines/color.md`](guidelines/color.md), [`guidelines/typography.md`](guidelines/typography.md), [`guidelines/layout.md`](guidelines/layout.md) — any UI work
- [`guidelines/copy.md`](guidelines/copy.md) — any prose: headings, body, empty states, button labels
- [`guidelines/motion.md`](guidelines/motion.md) — any animation, transition, or hover state
- [`guidelines/checklist.md`](guidelines/checklist.md) — quick self-review before you deliver

## Tokens

[`tokens/`](tokens/) holds a starting-point design token set (`tokens/deslop-tokens.css`, mirrored as JSON) that encodes these guidelines as concrete values. Use it as scaffolding: keep the role structure, adjust the values to the project. See [`tokens/README.md`](tokens/README.md).

## The one-line version

Make a deliberate choice for everything a template would otherwise decide for you.
