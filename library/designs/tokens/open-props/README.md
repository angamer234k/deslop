# Open Props (reference entry)

Reference notes for [Open Props](https://open-props.style), Adam Argyle's framework-agnostic CSS custom property set (MIT, verified against the repository LICENSE on 2026-12-16). No upstream files are bundled here.

## What it provides
- CSS custom properties for the dimensions most token sets ignore: easing curves, animation durations, size ramps, shadow presets, gradient stops, and z-index scales — not just color.
- Category-level imports (easings only, shadows only), so adopting part of the system costs nothing in unused CSS.
- Light/dark theme support and a Figma/Style Dictionary token JSON export alongside the CSS.

## Why it is in the library
Most "token set" thinking stops at color; Open Props shows what a complete decision surface looks like — including the motion tokens our motion.md treats as first-class (deliberate easings instead of default `ease` everywhere). Its pick-one-category model suits small projects that want craft defaults without a design system.

## Slop cautions
- Importing the full set and using defaults everywhere reproduces a different uniform look — the "Open Props site" tell. Choose categories deliberately and customize the brand-critical ones (color especially).
- Its gradient and animation presets are attractive; apply our motion.md and color.md restraint rules before reaching for them.

## Terms and usage
MIT — reuse, modification, and redistribution permitted with notice preserved. Redistribution status here is `not-included`; consult the upstream repo for actual files.
