# Carbon Design Tokens (reference entry)

Reference notes for the token system of IBM's [Carbon Design System](https://carbondesignsystem.com) (Apache-2.0, verified against the repository LICENSE on 2026-12-16). No upstream files are bundled here.

## What it provides
- Fully semantic token layers: raw values → theme tokens (e.g. `$layer`, `$text-secondary`) → component tokens, with the semantic layer as the intended consumption surface.
- Four complete themes (white, g10, g90, g100) spanning light and dark, each with the same semantic roles — a worked example of our "same roles, re-derived values" dark-mode rule.
- A layering token system for surface depth that replaces ad-hoc shadow stacks with registered background tints.
- Type, spacing, icon-size, and container tokens on the same semantic model.

## Why it is in the library
Carbon is the strongest public example of tokens-as-roles: components consume meaning (`text-secondary`), not hex values, which is exactly the discipline our tokens README asks for. Its four-theme model is a reference for extending a token set to dark mode without inventing a second palette.

## Slop cautions
- It is an enterprise system tuned for dense product UI; lifting its look wholesale onto a marketing site reads as borrowed identity, not coherence.
- Its depth (three token layers) is overkill for small projects — adopt the semantic discipline, not necessarily the full layer machinery.

## Terms and usage
Apache-2.0 — reuse and redistribution permitted with license/notice preservation (IBM's NOTICE requirements apply to redistribution). Redistribution status here is `not-included`; consult the upstream repo for actual files.
