# Primer Primitives (reference entry)

Reference notes for [Primer Primitives](https://github.com/primer/primitives), the token pipeline behind GitHub's design system (MIT, verified via repository/package metadata on 2026-12-16). No upstream files are bundled here.

## What it provides
- Token sources in JSON (Tokens Studio-compatible) with build steps emitting CSS variables, JS/TS, and other targets — a worked example of single-source, multi-target token distribution.
- Base primitives (raw values) separated from functional/semantic tokens (roles like `canvas.default`, `fg.muted`, `accent.fg`).
- Multiple functional color modes: light, dark, dark dimmed, and colorblind-safe variants of each — accessibility treated as a token concern, not an afterthought.
- Coverage beyond color: spacing, typography, border, shadow, motion, and breakpoint tokens.

## Why it is in the library
It demonstrates the pipeline this repo recommends: one JSON source of truth, generated per-platform outputs, semantics separated from raw values. Its colorblind-safe mode variants are a concrete answer to "verify the pairs that will actually touch" at system level.

## Slop cautions
- The token names are Primer-specific and map to GitHub's product UI; adopting its naming without its context produces confusing half-Primer systems.
- Generated outputs exist for npm consumption; do not import the package for one variable — take the pattern, not the bundle.

## Terms and usage
MIT — reuse, modification, and redistribution permitted with notice preserved. Redistribution status here is `not-included`; consult the upstream repo for actual files.
