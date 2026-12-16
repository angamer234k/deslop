# Contributing to DeSlop

DeSlop is collaborative: guidelines, platform adapters, library entries, and tools can be developed independently while following shared principles.

## Before contributing
- Read AGENTS.md, guidelines/principles.md, and guidelines/design-integrity.md.
- Search for existing entries before adding duplicates.
- Keep changes focused and explain the problem and trade-offs.

## Adding a library entry
1. Create library/designs/systems/<slug>/ or library/designs/tokens/<slug>/.
2. Add source.json using the schema in library/README.md.
3. Record canonical source, exact license and URL, attribution, retrieval date, and redistribution status.
4. Check separate font, icon, illustration, and asset licenses too.
5. Keep upstream files separate from DeSlop-authored notes and adaptations.
6. Do not copy tokens/assets until redistribution terms are clear. Obtain and record permission when required.
7. Document scope, limitations, and provenance in the entry README.

A manifest is metadata, not proof of legal review. Use unknown rather than guessing.

## Platform guides
Put platform-specific guidance under platforms/<platform>/ and framework-specific guidance below it. Shared principles belong in guidelines/.

## Parallel work
- Coordinate directory/file ownership before broad edits.
- Avoid simultaneous edits to README.md, AGENTS.md, and library/index.md.
- Treat library/index.md as generated: edit manifests, then run python scripts/update_library_index.py.
- Include a handoff note describing changes, remaining work, and decisions.

Quality beats quantity: contributions should be specific, accessible, platform-aware, and coherent.
