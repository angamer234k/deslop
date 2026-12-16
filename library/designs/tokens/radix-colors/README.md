# Radix Colors (reference entry)

Reference notes for [Radix Colors](https://www.radix-ui.com/colors), WorkOS's open-source color system (MIT, verified against the repository LICENSE on 2026-12-16). No upstream files are bundled here; this entry documents findings and deslop-relevant review.

## What it provides
- 12-step scales for 30+ hues, designed so adjacent steps have perceptually consistent contrast jumps.
- Light and dark variants of every scale, plus "auto" variants that switch with system preference.
- Translucent step pairs (alpha versions of each step) designed for overlaying on backgrounds — the under-the-hood trick behind its clean dark-mode surfaces.
- Semantic alias mappings (e.g. background, surface, text) layered on top of the raw scales.

## Why it is in the library
Its step structure directly implements two of our guidelines: a real scale with committed steps (typography.md's logic applied to color) and readable muted text by construction — the mid steps are calibrated rather than guessed. It is also the rare color system whose dark variants were designed, not inverted, which matches our color.md dark-theme zoning.

## Slop cautions
- Its popularity makes "Radix indigo/slate default theme" an emerging tell; use the scales, but choose hue and alias mapping deliberately per [Design System Integrity](../../../guidelines/design-integrity.md).
- The 12-step depth invites picking arbitrary steps ad hoc; alias semantic roles first, then reference aliases, or the scale becomes a grab bag.

## Terms and usage
MIT — reuse, modification, and redistribution permitted with notice preserved. Redistribution status here is `not-included`: consult the upstream repo for actual files.
