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
	Color = {
		bg = "#faf8f5",
		surface = "#ffffff",
		surfaceRaised = "#f1eee9",
		text = "#1f2921",
		muted = "#5c6660",
		accent = "#2f6b3f",
		accentHover = "#285a36",
		onAccent = "#ffffff",
		success = "#2f6b3f",
		warning = "#9a6b1f",
		danger = "#a13333",
		border = "#e3ded6",
		borderStrong = "#c9c2b6",
		focus = "#2f6b3f",
	},
	ShadowRaised = "0 1px 2px rgb(31 41 33 / 0.08), 0 4px 12px rgb(31 41 33 / 0.08)",
}

DeslopTokens.Dark = {
	Color = {
		bg = "#151a16",
		surface = "#1c221d",
		surfaceRaised = "#252c26",
		text = "#e6ebe7",
		muted = "#a2b0a5",
		accent = "#6fb97f",
		accentHover = "#85c794",
		onAccent = "#13271a",
		success = "#6fb97f",
		warning = "#d9a84e",
		danger = "#e08181",
		border = "#303831",
		borderStrong = "#454f47",
		focus = "#6fb97f",
	},
	ShadowRaised = "0 1px 2px rgb(0 0 0 / 0.4), 0 4px 12px rgb(0 0 0 / 0.4)",
}

return DeslopTokens
