# Color

## The default to question

A dark background with a purple-to-blue (or purple-to-pink) gradient accent, near-white text at full opacity, and one bright highlight color. This is the single most recognizable AI-generated palette.

## Defaults to prefer instead

- **Pick one accent, not a gradient family.** A single considered accent color — drawn from the project's domain, the brand, or even a deliberate unusual choice (deep green, oxblood, mustard, slate blue) — reads as more designed than any gradient.
- **Favor slightly-off neutrals.** Pure `#000`/`#fff` and neutral grays are fine; warm or cool-tinted neutrals (e.g. grays with a hint of the accent's hue) tend to feel more cohesive. Either is a valid choice — just make it one.
- **Constrain the palette before writing CSS.** Decide: background, surface, text, muted text, accent, accent-on-accent text. Roughly six roles. If you're adding a seventh color mid-page, stop and reconsider.

## Things to watch

- **Gradient use.** Gradients aren't banned — but a gradient as the hero background, the button fill, and the text highlight at once is the tell. One gradient used with restraint can be a deliberate brand choice.
- **Contrast is non-negotiable.** Low-contrast gray-on-dark text ("muted" everything) is both an accessibility failure and a slop marker. Muted text still needs readable contrast; reserve true de-emphasis for genuinely secondary content.
- **Dark mode isn't a default.** Choose light or dark based on the product and audience. Dark mode is not inherently more premium.
- **Semantic colors are functional, not decorative.** Success/warning/error colors should appear only where they mean something.

## When to break this

If the user asks for a specific palette, use it. If a real brand system exists, follow it. If the domain has strong color associations (a recycling service, a fintech dashboard), leaning into them is a considered choice, not slop.
