# Compact guidelines

Terse version of `guidelines/` for agents on tight context budgets. Same content, no elaboration. When a decision is close, read the full file; links inline.

**Principle:** slop = unmade decisions. Make a deliberate choice for everything a template would decide; vary deliberately across projects, not randomly; user requirements and real brand systems always override this file. [principles.md](principles.md)

**Color.** One accent hue with a stated reason; no gradient family. Six-ish roles (bg, surface, text, muted, accent, on-accent) + functional semantics. Tint neutrals with the accent hue at 5–15% saturation. Inventing from scratch, light theme: bg 96–98% lightness, body text 10–25%, muted 35–50%, accent 30–50%. Dark theme: bg 5–15%, text 90%+, muted 60–70%. Verify touching pairs: ≥4.5:1 body/muted/on-accent, ≥3:1 large text and accent elements. [color.md](color.md)

**Typography.** Font fits context; two families max with clear roles; honest fallback stacks. Real scale (e.g. 13/14/16/20/28/40/56), headings differ in weight + spacing not just size. Body 45–75ch line length. Line-height by role: tight display, roomy body. [typography.md](typography.md)

**Layout.** Structure from content, not template. Vary section rhythm; asymmetry where it helps; differentiate or replace uniform card grids. One depth model (borders / shadows / both-with-rule). One radius decision, matched to element size. Works at mobile width; empty/loading/error states if dynamic. [layout.md](layout.md)

**Copy.** Specifics over intensifiers ("seamlessly", "blazing fast" = cut). Headings name their content ("Features" is a placeholder). Vary sentence length; one voice; punctuation is a budget. UI copy: buttons say what they do, sentence case. No emoji bullets, no empty claims or testimonials. [copy.md](copy.md)

**Motion.** Every animation has a communicative job, else cut. Short (150–250ms), animate `transform`/`opacity` only, deliberate easing. Respect `prefers-reduced-motion`. No hover-scale-everything, no infinite background loops. [motion.md](motion.md)

**Tokens.** Start from [../tokens/deslop-tokens.compact.css](../tokens/deslop-tokens.compact.css) (minified) or [../tokens/deslop-tokens.json](../tokens/deslop-tokens.json); keep role structure, adjust values (accent, neutral tint, fonts, depth model) per project. [../tokens/README.md](../tokens/README.md)

**Machine-readable.** Tooling and rule-checking agents: [rules.json](rules.json) distills these guidelines (rule list, lightness zones, contrast minimums); prose files remain authoritative.

**Self-check:** could this page swap with another AI page unnoticed? Any undecidable "why is this so?" → revisit. Full version: [checklist.md](checklist.md)
