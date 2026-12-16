# Web platform

Scope: HTML, CSS, JavaScript, and web UI frameworks.

Develop guidance for semantic HTML, keyboard access, responsive composition, CSS tokens derived from one primary authority, contrast, focus visibility, reduced motion, and useful loading/empty/error states. Avoid generic page skeletons when the content does not call for them.

Keep this guide focused on web implementation; shared principles live in guidelines/.

## Tokens

[tokens/deslop-tokens.css](../../tokens/deslop-tokens.css) (annotated) and [tokens/deslop-tokens.compact.css](../../tokens/deslop-tokens.compact.css) (minified) provide a starting-point token set: light theme on `:root`, dark under `[data-theme="dark"]` with a system-preference fallback. Treat it as scaffolding under the project's one primary visual authority — see [tokens/README.md](../../tokens/README.md).
