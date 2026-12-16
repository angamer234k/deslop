# Typography

## The default to question

Inter (or Roboto / system-ui as an unconsidered fallback) at a generic scale, where headings are just bigger body text. Nothing here is wrong alone; Inter-everywhere is simply the most common AI choice, so it contributes to sameness.

## Defaults to prefer instead

- **Choose a font that fits the context.** A grotesque for a technical product, a serif for editorial or long-form content, a mono accent for developer tools, something warmer for a consumer brand. Free options with permissive licenses (Google Fonts, Fontsource, and similar) cover nearly every need — verify the license allows the intended use.
- **Use two families at most, with clear roles.** One for display/headings, one for body — or one family used well. Three or more is usually indecision.
- **Build a real scale.** Pick a ratio (or a hand-tuned set of steps) and commit: e.g. 14 / 16 / 20 / 28 / 40 / 56. Headings should differ from body in *weight and size and spacing*, not size alone.
- **Watch line length.** 45–75 characters per line for body text. Full-width paragraphs in a max-width container that ignores them read as machine-laid-out.
- **Set line-height by role.** Tight for display sizes, roomier for body. A single global line-height across all sizes is a missed decision.

## Things to watch

- **Letter-spacing on headings.** Slightly tight tracking on large display text usually looks better than default tracking; slightly loose tracking on small all-caps labels almost always does. This is a decision to make, not a constant to copy.
- **Weight contrast.** If every element is 400 or 700, you're missing the middle. Use 500/600 where a design system would.
- **Fallbacks are part of the choice.** Define sensible `font-family` fallback stacks; don't rely on a font loading to look right.
- **Numerals and details.** Tabular numerals in tables, proper quotes and dashes in copy, `font-feature-settings` where relevant — small things that separate crafted from generated.

## When to break this

System font stacks are a *good* choice for performance-first or content-first sites — when chosen deliberately. Inter is a fine typeface; the problem is it being the unconsidered default everywhere. If you use it, use it on purpose and differentiate elsewhere.
