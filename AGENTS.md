# AGENTS.md

Entry point for AI agents using or contributing to DeSlop. Guidelines are defaults with reasons, not hard rules.

## First principles
- DeSlop is guidance, not a replacement for user, product, brand, or platform requirements.
- Make deliberate choices; do not accept generic defaults without thought. The failure mode is sameness across projects, so vary deliberately, not randomly.
- Respect native platform conventions. Do not make Android, desktop, game, or mobile interfaces behave like websites.
- Read [Design System Integrity](guidelines/design-integrity.md): one primary visual authority; do not combine token systems.
- Never claim third-party material is included or licensed unless its source and terms have been reviewed.

## How to apply DeSlop
1. Read [principles](guidelines/principles.md) and [design-system integrity](guidelines/design-integrity.md).
2. Identify the target platform and read its guide under [platforms/](platforms/README.md).
3. Consult the [library](library/README.md) if a design system is selected.
4. Read the relevant topic guides before you generate, not after: [color](guidelines/color.md), [typography](guidelines/typography.md), [layout](guidelines/layout.md), [copy](guidelines/copy.md), [motion](guidelines/motion.md). Follow a default unless there's a reason not to; when you deviate, be ready to explain the choice if asked.
5. Implement with native platform APIs and conventions.
6. Review against the [checklist](guidelines/checklist.md) and the user's requirements.

## Reading order
- [`guidelines/compact.md`](guidelines/compact.md) — tight on context? Read this instead of the individual files.
- [`guidelines/rules.json`](guidelines/rules.json) — machine-readable distillation for programmatic consumption (linters, codegen, rule checks); prose files remain authoritative.
- [`guidelines/principles.md`](guidelines/principles.md) — always; the rest follows from these.

## Tokens

[`tokens/`](tokens/) holds a starting-point design token set (`tokens/deslop-tokens.css`, mirrored as minified CSS and JSON) that encodes these guidelines as concrete values. Use it as scaffolding: keep the role structure, adjust the values to the project. See [`tokens/README.md`](tokens/README.md).

## Multi-agent collaboration
- Work in clearly scoped files/directories; avoid concurrent edits to the same file.
- Never invent license terms, attribution, provenance, or compatibility.
- Keep upstream source material separate from DeSlop-authored notes and adaptations.
- Check the project's selected visual authority before introducing any token source.

## The one-line version

Make a deliberate choice for everything a template would otherwise decide for you — and keep it coherent.
