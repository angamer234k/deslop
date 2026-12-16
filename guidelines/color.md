# Color

## The default to question

A dark background with a purple-to-blue (or purple-to-pink) gradient accent, near-white text at full opacity, and one bright highlight color. This is the single most recognizable AI-generated palette.

## Defaults to prefer instead

- **Pick one accent, not a gradient family.** A single considered accent color — drawn from the project's domain, the brand, or even a deliberate unusual choice (deep green, oxblood, mustard, slate blue) — reads as more designed than any gradient. If you're inventing the whole palette yourself, see the derivation workflow below.
- **Favor slightly-off neutrals.** Pure `#000`/`#fff` and neutral grays are fine; warm or cool-tinted neutrals (e.g. grays with a hint of the accent's hue) tend to feel more cohesive. Either is a valid choice — just make it one.
- **Constrain the palette before writing CSS.** Decide: background, surface, text, muted text, accent, accent-on-accent text. Roughly six roles. If you're adding a seventh color mid-page, stop and reconsider.

## Inventing a palette from scratch

When no brand or user palette exists and you're choosing freely, derive it deliberately rather than reaching for defaults. Work hue → lightness → contrast, in that order.

### 1. Choose the hue with intent

Pick one accent hue from something real: the domain (green for a plant shop, isn't cliché if it's *chosen*), the mood (calm, urgent, playful), or a deliberate unusual choice. In HSL or OKLCH terms, any hue works — what matters is that you can say *why this hue*. If your answer is "it looks modern", that's the purple-gradient reflex again.

### 2. Zone the lightness by role

Each role has a natural lightness range; staying inside it is what keeps a palette from being TOO dark or TOO light. For a **light theme**:

- **Backgrounds: very light but not white-flat.** Roughly 96–98% lightness for the page background, pure white or near for raised surfaces. Below ~94% the whole page starts feeling dim unless it's deliberate.
- **Body text: very dark but not black.** Roughly 10–25% lightness. Pure `#000` on white is harsh; near-black with a hint of the accent hue reads better.
- **Muted text: the dangerous middle.** This is where "too light" fails happen. Keep it around 35–50% lightness — light enough to de-emphasize, dark enough to stay readable. If you have to squint at real content, it's too light.
- **Accent: mid-range.** Around 30–50% lightness. Too dark and it stops feeling like an accent; too light and white text on it (or it on white backgrounds) stops working.

A **dark theme** mirrors this: backgrounds roughly 5–15% lightness (not pure black), text around 90%+, muted text around 60–70% (never the 30–40% "gray on dark" tell), accent often *lightened* 10–20 points from its light-theme version so it stays vivid on dark.

### 3. Verify the pairs that will actually touch

Contrast is a property of *pairs*, not colors. Check the combinations the page really produces, against WCAG contrast ratios (a contrast checker or a few lines of code computing relative luminance does this):

- body text on background and on surfaces: **≥ 4.5:1**
- large text (≥ 24px, or ≥ 18.5px bold) on its background: **≥ 3:1**
- text on accent (buttons, badges): **≥ 4.5:1**
- accent-on-background as text or icon: **≥ 3:1** for meaningful elements
- muted text on background: **≥ 4.5:1** — this is the pair most often quietly failing

Fix failures by moving lightness apart, not by adding outlines or bolding your way around them.

### 4. Build the neutrals from the accent

Tint the grays with the accent hue: keep saturation low (roughly 5–15%) and hold the hue constant across all neutrals so the palette coheres. You need fewer steps than you think: background, raised surface, border, text, muted text. Test adjacent steps against each other — if two surfaces are within ~2% lightness of each other, either separate them or merge them.

### 5. Sanity-check in context, not as swatches

A palette that looks good as five squares can fail on a real page. Render a real section — heading, body, muted text, a button, a border — before committing. Check it at both normal size and zoomed-out, and on the actual background the page uses.

## Things to watch

- **Gradient use.** Gradients aren't banned — but a gradient as the hero background, the button fill, and the text highlight at once is the tell. One gradient used with restraint can be a deliberate brand choice.
- **Contrast is non-negotiable.** Low-contrast gray-on-dark text ("muted" everything) is both an accessibility failure and a slop marker. Muted text still needs readable contrast; reserve true de-emphasis for genuinely secondary content.
- **Dark mode isn't a default.** Choose light or dark based on the product and audience. Dark mode is not inherently more premium.
- **Semantic colors are functional, not decorative.** Success/warning/error colors should appear only where they mean something.

## When to break this

If the user asks for a specific palette, use it. If a real brand system exists, follow it. If the domain has strong color associations (a recycling service, a fintech dashboard), leaning into them is a considered choice, not slop.
