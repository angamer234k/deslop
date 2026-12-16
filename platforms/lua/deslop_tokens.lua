--!strict
-- Generated from tokens/deslop-tokens.json by scripts/generate_platform_tokens.py. Do not edit by hand; regenerate instead.
--
-- One primary visual authority per project:
-- see guidelines/design-integrity.md before adopting this starting point.

local DeslopTokens = {}

DeslopTokens.Shared = {
	FontBody = "\"Source Sans 3\", \"Segoe UI\", system-ui, sans-serif",
	FontDisplay = "\"Fraunces\", Georgia, serif",
	TextXs = "0.8125rem",
	TextSm = "0.875rem",
	TextBase = "1rem",
	TextLg = "1.25rem",
	TextXl = "1.75rem",
	Text2xl = "2.5rem",
	Text3xl = "3.5rem",
	LeadingTight = "1.1",
	LeadingSnug = "1.3",
	LeadingBody = "1.6",
	TrackingTight = "-0.02em",
	TrackingNormal = "0",
	TrackingWide = "0.06em",
	Measure = "65ch",
	Space1 = "0.25rem",
	Space2 = "0.5rem",
	Space3 = "0.75rem",
	Space4 = "1rem",
	Space5 = "1.5rem",
	Space6 = "2rem",
	Space7 = "3rem",
	Space8 = "4rem",
	Space9 = "6rem",
	RadiusSm = "0.25rem",
	RadiusMd = "0.5rem",
	RadiusLg = "0.75rem",
	MotionDurationFast = "150ms",
	MotionDurationBase = "250ms",
	MotionDurationSlow = "400ms",
	LayoutContainer = "72rem",
	LayoutContainerText = "42rem",
}
DeslopTokens.Shared.EaseEntry = { 0, 0, 0.2, 1 }
DeslopTokens.Shared.EaseExit = { 0.4, 0, 1, 1 }

DeslopTokens.Light = {
	Color.bg = "#faf8f5",
	Color.surface = "#ffffff",
	Color.surfaceRaised = "#f1eee9",
	Color.text = "#1f2921",
	Color.muted = "#5c6660",
	Color.accent = "#2f6b3f",
	Color.accentHover = "#285a36",
	Color.onAccent = "#ffffff",
	Color.success = "#2f6b3f",
	Color.warning = "#9a6b1f",
	Color.danger = "#a13333",
	Color.border = "#e3ded6",
	Color.borderStrong = "#c9c2b6",
	Color.focus = "#2f6b3f",
	ShadowRaised = "0 1px 2px rgb(31 41 33 / 0.08), 0 4px 12px rgb(31 41 33 / 0.08)",
}

DeslopTokens.Dark = {
	Color.bg = "#151a16",
	Color.surface = "#1c221d",
	Color.surfaceRaised = "#252c26",
	Color.text = "#e6ebe7",
	Color.muted = "#a2b0a5",
	Color.accent = "#6fb97f",
	Color.accentHover = "#85c794",
	Color.onAccent = "#13271a",
	Color.success = "#6fb97f",
	Color.warning = "#d9a84e",
	Color.danger = "#e08181",
	Color.border = "#303831",
	Color.borderStrong = "#454f47",
	Color.focus = "#6fb97f",
	ShadowRaised = "0 1px 2px rgb(0 0 0 / 0.4), 0 4px 12px rgb(0 0 0 / 0.4)",
}

return DeslopTokens
