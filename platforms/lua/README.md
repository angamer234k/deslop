# Lua / Luau

Scope: Lua interfaces, including Roblox UI built with Luau and other Lua UI environments.

Respect host-engine UI primitives, layout, input, and lifecycle. In Roblox, account for ScreenGui, GuiObjects, UIListLayout, UIGridLayout, UIConstraints, UIScale, and safe areas where relevant. Prefer responsive constraints over hard-coded positions. Centralize theme values under one primary visual authority and preserve performance constraints.

Do not assume every Lua project is Roblox; label engine-specific guidance.
