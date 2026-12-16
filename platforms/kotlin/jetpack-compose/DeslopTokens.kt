// Generated from tokens/deslop-tokens.json by scripts/generate_platform_tokens.py. Do not edit by hand; regenerate instead.
//
// Add a package line for your module. Values mirror tokens/deslop-tokens.json;
// see tokens/README.md and guidelines/design-integrity.md before adopting:
// this set is a starting point, and one project has one primary visual authority.
import androidx.compose.animation.core.CubicBezierEasing
import androidx.compose.ui.graphics.Color

object DeslopTokens {
    // Shared (unit-bearing values as authored; adapt units to context)
    val FontBody: String = "\"Source Sans 3\", \"Segoe UI\", system-ui, sans-serif"
    val FontDisplay: String = "\"Fraunces\", Georgia, serif"
    val TextXs: Float = 0.8125f // 0.8125rem
    val TextSm: Float = 0.875f // 0.875rem
    val TextBase: Float = 1.0f // 1rem
    val TextLg: Float = 1.25f // 1.25rem
    val TextXl: Float = 1.75f // 1.75rem
    val Text2xl: Float = 2.5f // 2.5rem
    val Text3xl: Float = 3.5f // 3.5rem
    val LeadingTight: Float = 1.1f // 1.1
    val LeadingSnug: Float = 1.3f // 1.3
    val LeadingBody: Float = 1.6f // 1.6
    val TrackingTight: Float = -0.02f // -0.02em
    val TrackingNormal: Float = 0.0f // 0
    val TrackingWide: Float = 0.06f // 0.06em
    val Measure: String = "65ch" // ch units; approximate in dp per font metrics
    val Space1: Float = 0.25f // 0.25rem
    val Space2: Float = 0.5f // 0.5rem
    val Space3: Float = 0.75f // 0.75rem
    val Space4: Float = 1.0f // 1rem
    val Space5: Float = 1.5f // 1.5rem
    val Space6: Float = 2.0f // 2rem
    val Space7: Float = 3.0f // 3rem
    val Space8: Float = 4.0f // 4rem
    val Space9: Float = 6.0f // 6rem
    val RadiusSm: Float = 0.25f // 0.25rem
    val RadiusMd: Float = 0.5f // 0.5rem
    val RadiusLg: Float = 0.75f // 0.75rem
    val MotionDurationFast: Int = 150 // 150ms
    val MotionDurationBase: Int = 250 // 250ms
    val MotionDurationSlow: Int = 400 // 400ms
    val LayoutContainer: Int = 1152 // 72rem
    val LayoutContainerText: Int = 672 // 42rem

    val EaseEntry = CubicBezierEasing(0f, 0f, 0.2f, 1f)
    val EaseExit = CubicBezierEasing(0.4f, 0f, 1f, 1f)

    object Light {
        val ColorBg = Color(0xFFFAF8F5)
        val ColorSurface = Color(0xFFFFFFFF)
        val ColorSurfaceRaised = Color(0xFFF1EEE9)
        val ColorText = Color(0xFF1F2921)
        val ColorMuted = Color(0xFF5C6660)
        val ColorAccent = Color(0xFF2F6B3F)
        val ColorAccentHover = Color(0xFF285A36)
        val ColorOnAccent = Color(0xFFFFFFFF)
        val ColorSuccess = Color(0xFF2F6B3F)
        val ColorWarning = Color(0xFF9A6B1F)
        val ColorDanger = Color(0xFFA13333)
        val ColorBorder = Color(0xFFE3DED6)
        val ColorBorderStrong = Color(0xFFC9C2B6)
        val ColorFocus = Color(0xFF2F6B3F)
        // shadow.raised maps to elevation/shadow per the primary visual authority;
        // authored value: "0 1px 2px rgb(31 41 33 / 0.08), 0 4px 12px rgb(31 41 33 / 0.08)"
    }

    object Dark {
        val ColorBg = Color(0xFF151A16)
        val ColorSurface = Color(0xFF1C221D)
        val ColorSurfaceRaised = Color(0xFF252C26)
        val ColorText = Color(0xFFE6EBE7)
        val ColorMuted = Color(0xFFA2B0A5)
        val ColorAccent = Color(0xFF6FB97F)
        val ColorAccentHover = Color(0xFF85C794)
        val ColorOnAccent = Color(0xFF13271A)
        val ColorSuccess = Color(0xFF6FB97F)
        val ColorWarning = Color(0xFFD9A84E)
        val ColorDanger = Color(0xFFE08181)
        val ColorBorder = Color(0xFF303831)
        val ColorBorderStrong = Color(0xFF454F47)
        val ColorFocus = Color(0xFF6FB97F)
        // shadow.raised maps to elevation/shadow per the primary visual authority;
        // authored value: "0 1px 2px rgb(0 0 0 / 0.4), 0 4px 12px rgb(0 0 0 / 0.4)"
    }
}
