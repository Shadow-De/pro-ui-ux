# Mobile: iOS and Android

Contents: shared rules, iOS, Android, cross-platform, checks.

Platform guidance changes every year. The figures below were checked in December 2026. If you can browse and the job depends on a new OS feature, confirm it at developer.apple.com/design or developer.android.com/design.

## Shared rules

- **Thumb first.** Main actions in the lower half; rare or destructive ones further away.
- **Native controls by default.** Pickers, share sheets, switches and back gestures carry habits and accessibility for free. Spend custom work on the signature, not on a new date picker.
- **Same product, different accents.** Share brand, content and structure across platforms. Let navigation, controls, type and motion follow each system.
- **Text grows.** Use system text styles, avoid fixed heights around text, and test at the largest accessibility size. Rows may need to become stacks.
- **Gestures need a visible twin.** Anything swiped must also be reachable by a button or menu.
- **Permissions** come after a tap that explains itself, one at a time.
- **Haptics** for confirmation, selection and errors only.
- **Keyboard**: correct type, autofill, next and done; the active field and the main button stay visible.
- **Network**: show saved content at once, refresh quietly, and use optimistic updates with undo.

| | iOS | Android |
|---|---|---|
| Tap target | 44x44 pt default, 28x28 pt floor | 48x48 dp minimum |
| Body text | 17 pt, never under 11 pt | 16 sp body, 14 sp secondary, 11-12 sp labels only |
| Side margin | 16-20 pt | 16 dp compact, 24 dp wider |
| Top-level navigation | tab bar | navigation bar on phones, rail on larger windows |
| Font | SF Pro / New York, or brand font through Dynamic Type | Roboto / Google Sans family, or brand font in sp |
| Icons | SF Symbols | Material Symbols |

## iOS

**Layers.** Current iOS puts controls and navigation on a floating Liquid Glass layer above the content.
- Standard bars, sheets and menus adopt it by themselves. Use them and remove custom bar backgrounds.
- Keep glass out of the content layer. Glass cards in a list are the quickest way to make an app look like an imitation.
- Use the regular variant when there is text or a busy background. Keep the clear variant for controls over photos and video, with a dimming layer if the media is bright.
- People can now make the glass clearer or more tinted in Settings, and can reduce transparency or raise contrast. Check legibility in those modes and never depend on one exact translucency.

**Navigation**
- Tab bar for places, toolbar for actions. Three to five tabs, one-word labels, filled symbols. No "More" tab if it can be avoided.
- Keep tabs visible as people move deeper; only a modal covers them. Never disable or hide a tab; explain the empty section instead.
- Search can be its own tab at the trailing end.
- Push for going deeper, sheet for a short side task, full-screen cover for focused creation. Preserve the edge-swipe back.
- Large title at the top level, inline title when deeper.

**Feel**: springs with little bounce, transitions that zoom from the tapped item, continuous corners. On iPad, use a sidebar and columns and not a stretched phone.

**SwiftUI pointers**: `TabView` with `Tab`, `NavigationStack`, `.toolbar`, `.sheet` with detents, `.searchable`, semantic fonts (`.body`, `.headline`), semantic colours, `.contentTransition(.numericText())` for changing numbers, `.sensoryFeedback`.

## Android

**Material 3 Expressive** is the current language: stronger shape and type contrast, springs, and colour roles that can come from the user's wallpaper.
- Expressive does not mean loud everywhere. Use the bigger shape, type or motion on the one key action per screen.
- Use colour **roles** (primary, surfaceContainer, onSurfaceVariant), not raw hex in components. Decide on purpose whether to allow dynamic colour; a strong brand may keep its own scheme.
- Show depth with surface container tones before shadows.

**Navigation**
- Navigation bar with three to five labelled destinations on phones. The shorter flexible bar replaces the older tall one.
- Use a navigation rail on medium and wider windows; it can expand. The classic navigation drawer is deprecated in the Expressive update, so do not start new designs with it.
- One FAB at most, for the main creative action. If there is no such action, have no FAB.
- Bottom sheets for choices; a snackbar with Undo is better than an "Are you sure?" dialog.

**System fit**
- Draw edge to edge, and pad with window insets so bars and the camera cut-out never cover content.
- Support predictive back: the previous screen peeks in during the gesture.
- Lay out by window width: under 600 dp one pane, 600-839 dp one or two, 840 dp and up two panes. Foldables change size while the app is open, so keep state.

**Motion**: spatial springs for position and size (slight overshoot is fine), effects springs for colour and opacity (no overshoot).

**Compose pointers**: `Scaffold`, `NavigationSuiteScaffold`, `ListDetailPaneScaffold`, `MaterialTheme.motionScheme`, `WindowInsets.safeDrawing`, `minimumInteractiveComponentSize()`, `SharedTransitionLayout`.

## Cross-platform (React Native, Flutter, PWA)

- Use platform-aware navigation and controls (native tabs and stack, adaptive widgets). A Material FAB on iPhone or an iOS-style switch on Android signals a port.
- Keep brand tokens shared, and let radius, type family, ripple or highlight, and transitions vary per platform.
- Do not fake Liquid Glass with a blurred rectangle. Use the native view where the framework offers it, or a solid bar.
- PWA: respect `env(safe-area-inset-*)`, use `dvh`, set theme colour for both modes, provide in-app back, and design the install prompt as a benefit shown after real use.

## Checks

Small phone (about 360 dp / 375 pt wide), large phone, largest text size, dark mode, reduced motion, screen reader order, offline, keyboard open, right-to-left if relevant, and a phone two or three years old.
