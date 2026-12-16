# Design System Integrity

> **Core rule: one project, one primary visual authority. Do not mix token systems.**

A project's visual language needs one coherent source of truth. Choose one primary design system (or one deliberately authored project-specific system) to govern its visual tokens and decisions.

Do not combine unrelated token sets into a hybrid identity: for example, one system's colors, another's typography, a third's shape radii, and a fourth's elevation values. Their scales and semantic assumptions may conflict, producing an interface that feels like several libraries were thrown together.

## The primary authority governs
- Color roles and palette relationships.
- Typography families, roles, and scale.
- Spacing and sizing scale.
- Shape and corner treatment.
- Elevation, borders, and surface hierarchy.
- Motion and interaction feedback.
- Component visual language.

If a system lacks a category, define a project-specific extension that follows its conventions. Do not silently import a second system's tokens to fill the gap.

## Allowed
- One primary system with documented project-specific extensions.
- Native or headless components whose visual styling comes from the primary system.
- Non-visual libraries for behavior, accessibility, state, or infrastructure.
- Deliberate migrations with a clear boundary and one authority at each stage.
- Separate products/surfaces with separately declared, internally coherent authorities.

## Not allowed by default
- Material Design colors + Fluent typography + arbitrary Apple-style radii.
- Combining unrelated spacing, elevation, or shape scales without a deliberate migration/design rationale.
- Importing a second library's theme just to get a convenient component.
- Treating attractive individual tokens as a coherent design system.

## Integration is not token mixing
A project can use a headless component library for accessible behavior while styling it entirely through its one primary system. Ask: which system has final authority over the rendered visual language? There must be one clear answer.

## Agent behavior
1. Inspect project documentation, theme files, and configuration for an existing authority.
2. Preserve it and extend it carefully if present.
3. If none exists, choose one coherent authority based on user requirements and platform conventions; ask if the choice materially affects product identity.
4. Never silently mix token systems.
5. If existing code conflicts, report it and propose consolidation or migration before layering on another system.

This is a core principle, not a preference for any vendor or aesthetic.
