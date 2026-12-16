# Design tokens

A starting-point token set that encodes the defaults from [`guidelines/`](../guidelines/): role-based color, a real type scale, one spacing system, one depth model, and purposeful motion. **Keep the role structure; adjust the values to each project.** Shipping these values unmodified into every project would just recreate slop with a different palette.

## Files

- [`deslop-tokens.css`](deslop-tokens.css) — CSS custom properties on `:root`, ready to `@import` or copy into a project. Includes a `prefers-reduced-motion` path.
- [`deslop-tokens.compact.css`](deslop-tokens.compact.css) — the same tokens, minified, no comments. For agents and pipelines on tight context budgets: same variables, a fraction of the tokens spent reading them.
- [`deslop-tokens.json`](deslop-tokens.json) — the same tokens as JSON, for programmatic consumption (codegen, linting, other languages).

The files mirror each other; if you change one, change all. A comparison check (`:root` vars vs JSON vs compact) is a cheap way to enforce that.

## Consuming

**CSS:** import or paste, then use roles — never raw values — in component styles:

```css
@import "deslop-tokens.css";

.card {
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  padding: var(--space-5);
  color: var(--color-text);
}
```

**JSON:** read `deslop-tokens.json` and emit whatever your target needs (CSS variables, Tailwind theme extension, Sass variables, Swift/Compose constants). Each top-level group is a token category; values are plain strings.

## Customizing for a project

Decide these before generating anything, per [`guidelines/principles.md`](../guidelines/principles.md):

1. **Accent** — one color drawn from the domain, brand, or a deliberate unusual choice. Update `--color-accent`, `--color-accent-hover`, `--color-focus`, and keep `--color-success` distinct if it would collide.
2. **Neutral tint** — warm, cool, or neutral; match the accent's hue family. The example is warm to match its green accent.
3. **Type families** — two at most, with clear roles and honest fallbacks. The example pairs a serif display face with a humanist sans body; swap for the context (verify font licenses before shipping a webfont).
4. **Depth model** — the example is borders-first with a single shadow step. Alternatives: shadow-only, flat/borders-only. Pick one and hold it.
5. **Dark mode** — not a default. If the project needs it, define the same roles again under a `prefers-color-scheme` or `[data-theme]` block rather than inverting ad hoc.

Everything else (spacing, scale, durations) usually survives as-is.

## Rules the tokens enforce by construction

- **Seven-ish color roles.** If a design reaches for a role that isn't here, that's the checklist moment to reconsider, not to add `--color-accent-2`.
- **Fixed scale steps.** Off-scale values (`font-size: 17px`) are visible smells.
- **One shadow token.** Layering multiple shadows means the depth model was abandoned.
- **Zeroed durations under reduced motion.** Animations still "work", they just don't move.

## Status

Hand-maintained and intentionally small. If the project later needs theming, multi-brand variants, or a build step, revisit before growing the JSON format further.
