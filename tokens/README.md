# Design tokens

![deslop token palette — light and dark themes](palette.svg)

A starting-point token set that encodes the defaults from [`guidelines/`](../guidelines/): role-based color, a real type scale, one spacing system, one depth model, and purposeful motion. **Keep the role structure; adjust the values to each project.** Shipping these values unmodified into every project would just recreate slop with a different palette.

The palette above is generated from [`deslop-tokens.json`](deslop-tokens.json) by `scripts/generate_platform_tokens.py`, so it always matches the tokens.

## Files

- [`deslop-tokens.css`](deslop-tokens.css) — CSS custom properties: light theme on `:root`, dark theme under `[data-theme="dark"]` with a system-preference fallback. Includes a `prefers-reduced-motion` path.
- [`deslop-tokens.compact.css`](deslop-tokens.compact.css) — the same tokens, minified, no comments. For agents and pipelines on tight context budgets.
- [`deslop-tokens.json`](deslop-tokens.json) — single source of truth (v0.2): `shared` groups (type, spacing, radius, motion, layout) plus `themes.light` and `themes.dark`, each carrying the full color role set and its shadow. Platform adapters are generated from this file.

The files mirror each other; if you change one, change all — or change the JSON and regenerate (see below).

## Themes

Light is the default (`:root`); dark re-derives the same roles rather than inverting, following the dark zones in [`guidelines/color.md`](../guidelines/color.md). One visual authority per project: never mix values from both themes in one surface ([Design System Integrity](../guidelines/design-integrity.md)).

```css
<!-- pin a theme explicitly -->
<html data-theme="dark">
```

Without the attribute, `prefers-color-scheme` decides; `data-theme="light"` opts out of the dark fallback.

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

**JSON:** read `deslop-tokens.json` — shared groups plus per-theme `color`/`shadow` — and emit whatever your target needs. Each top-level group is a category; values are plain strings.

**Other platforms:** generated adapters exist for Jetpack Compose (`platforms/kotlin/jetpack-compose/DeslopTokens.kt`), Luau (`platforms/lua/deslop_tokens.lua`), and Python (`platforms/python/deslop_tokens.py`). They are committed like `library/index.md` and regenerated, never hand-edited:

```sh
python scripts/generate_platform_tokens.py
```

If your platform is missing, prefer writing a new emitter into that script over hand-maintaining another copy of the values.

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

The JSON file is the single source of truth; CSS variants and platform adapters derive from it. Dark theme ships as a re-derived sibling of the light roles, not a separate palette. If the project later needs multi-brand variants or more targets, extend the generator and the themes structure before forking the values.

For curated external token collections with license review, see the [design library](../library/designs/tokens/).
