# DeSlop Design Library

A curated catalog of external design systems and token collections, plus DeSlop-authored notes. Listing a source does not grant permission to copy or redistribute it.

## Organization
- designs/systems/<slug>/ — broader systems: principles, components, patterns, and potentially tokens.
- designs/tokens/<slug>/ — standalone token collections.
- index.md — generated from each entry's source.json manifest.

A design system may contain tokens; a token collection is not necessarily a complete design system.

## Manifest schema

Each entry needs source.json, for example:

    {
      "name": "Example Design System",
      "kind": "system",
      "source_url": "https://example.com/",
      "repository_url": "https://github.com/example/project",
      "license": "Apache-2.0",
      "license_url": "https://example.com/license",
      "attribution": "Required; see upstream terms",
      "redistribution": "not-included",
      "status": "research",
      "retrieved": "YYYY-MM-DD",
      "notes": "Scope and review note."
    }

Use kind= tokens for token collections. Use unknown rather than guessing. Redistribution values: not-included, permitted, restricted, unknown. Status values: research, reviewed, archived. A reviewed status means the relevant terms were checked and documented; it is not legal advice. Record any permission, its date, scope, and grantor in the entry README.

## Provenance
Link the canonical source, credit authors as required, identify modifications, preserve notices, and track separate licenses for fonts/icons/assets. Never imply upstream work is DeSlop-authored. Do not copy upstream files until redistribution rights are clear.

## Catalog
Run python scripts/update_library_index.py. Do not edit index.md manually; CI refreshes it on metadata changes and on a schedule.
