<p align="center">
  <img src="assets/preview/hero.png" alt="muse-ai-ui — Muse-style UI design system, Agent Skill and CSS kit" width="100%">
</p>

<p align="center">
  <a href="LICENSE"><img alt="MIT License" src="https://img.shields.io/badge/license-MIT-2f7cf6?style=flat-square"></a>
  <a href="https://saul-dsh.github.io/muse-ai-ui/"><img alt="Live demo" src="https://img.shields.io/badge/demo-GitHub%20Pages-22c55e?style=flat-square"></a>
  <a href="SKILL.md"><img alt="Agent Skill" src="https://img.shields.io/badge/Agent%20Skill-SKILL.md-111827?style=flat-square"></a>
  <a href="references/windows-app.md#6-33-recheck"><img alt="Muse 6.33 key-diff review" src="https://img.shields.io/badge/Muse-6.33%20key--diff%20review-16a34a?style=flat-square"></a>
  <a href="https://github.com/saul-dsh/muse-ai-ui/releases/tag/v0.1.0"><img alt="Release v0.1.0" src="https://img.shields.io/badge/release-v0.1.0-f59e0b?style=flat-square"></a>
  <a href="#support-scope"><img alt="Platforms" src="https://img.shields.io/badge/platform-Desktop%20%2B%20Mobile-0ea5e9?style=flat-square"></a>
</p>

<p align="center">
  <b>An unofficial, Muse-style UI specification, Agent Skill and CSS component kit.</b><br>
  <a href="https://saul-dsh.github.io/muse-ai-ui/">Live preview</a> ·
  <a href="#quick-start">Quick start</a> ·
  <a href="#support-scope">Support scope</a> ·
  <a href="SKILL.md">SKILL.md</a> ·
  <a href="references/evidence.md">Evidence grades</a> ·
  <a href="README.zh-CN.md">简体中文</a>
</p>

> [!WARNING]
> **Unofficial project.** This repository is not affiliated with, sponsored by, or endorsed by Meta or muse.ai. It is a compatibility-style reference for learning and implementation. No brand fonts, icon files, Lottie source files, or brand assets are redistributed here; preview images are rendered from this repository's own static demos. Do not present derived work as the official product. See [`NOTICE.md`](NOTICE.md) and [`assets/NOTICE.md`](assets/NOTICE.md).

This repository breaks down the **muse.ai** (Meta's personal AI assistant Muse) Web, Windows desktop and mobile UI into a reusable **Agent Skill**, design specification and CSS kit. Measurements come from authenticated DOM snapshots, computed styles and static analysis of the Windows MSIX package: desktop three-column shell, mobile route pages, light/dark themes, and secondary pages and sheets (50+ DOM/style snapshots in total, not 50+ unique pages). See [`references/coverage.md`](references/coverage.md) and [`references/evidence.md`](references/evidence.md) for per-screen coverage, evidence grades and gaps.

## Why this exists

- **An Agent Skill, not a loose pile of notes**: `SKILL.md` maps tasks to the exact reference files, followed by design principles, implementation steps and a delivery checklist. `references/content-rules.md` turns button wrapping, truncation and copy rules into executable constraints.
- **Specs that become code**: `assets/muse-tokens.css` keeps the original token names; `assets/muse-kit.css` provides `.muse-*` component classes; `assets/muse-windows.css` covers the Windows desktop shell. A single-file bundle lives in `dist/`.
- **Detail down to the pixel and motion curve**: from the 78px Dock, 60px sticky route header, segmented slider, search pill and custom scrollbar to 22px-corner chat bubbles, 36/44px buttons, 500/300ms bottom sheets and semantic linear Lottie micro-interactions.
- **Evidence is graded**: A (authenticated rendered measurements), B (source rules), C (MSIX static analysis), D (inference) and P (project rules) are kept separate. 2026-12-19 added a static key-diff review of `Facebook.Muse_6.33.100.0` ([`review notes`](references/windows-app.md#6-33-recheck)); this is not a full re-capture or a logged-in screenshot pass.

## Who it is for

**Good fit**

- Developers or agents building a Muse-style AI chat shell on desktop Web, Windows (WebView2/WinUI/Electron/Tauri) or mobile Web who need measured tokens, component sizes, motion parameters and copy constraints.
- Teams using an Agent Skill (for example Claude Code or other skill-aware agents) to generate UI that must stay visually consistent with a reference product.
- People who need a documented, testable baseline for content rules, accessibility, state coverage and evidence boundaries.

**Not a fit**

- Anyone looking for official Meta assets, fonts, logos, Lottie files or production-ready Meta source code. None of those are included.
- Native iOS/Android app implementation guidance: mobile data here is mobile Web measured under Chromium device emulation, not native app internals or real-device results.
- A drop-in component framework with JavaScript behavior. This project ships CSS, docs, demo HTML and Python checkers; focus trapping, sheet behavior and live-region wiring must be implemented by the host app following [`references/accessibility.md`](references/accessibility.md).

## Live preview and gallery

**GitHub Pages gallery**: [https://saul-dsh.github.io/muse-ai-ui/](https://saul-dsh.github.io/muse-ai-ui/) — links to all three demos, token swatches and quick-start snippets. The demo files are also directly browsable:

- [`assets/demo.html`](assets/demo.html) — desktop three-column shell + Dock + bubbles + right panel
- [`assets/demo-mobile.html`](assets/demo-mobile.html) — mobile main chat, 390×844
- [`assets/demo-mobile-routes.html`](assets/demo-mobile-routes.html) — mobile `/feed`, `/ideas`, `/goals`, `/library` and menus

> Preview images below are rendered from the repository's own `assets/demo*.html` static demos, not muse.ai production screenshots. They contain no real accounts, avatars, emails or brand assets.

**Desktop · light / dark**

<p align="center">
  <img src="assets/preview/desktop-light.png" width="49%" alt="Muse-style desktop light demo: 72px Dock, conversation sidebar, chat stream and right panel">
  <img src="assets/preview/desktop-dark.png" width="49%" alt="Muse-style desktop dark demo">
</p>

<p align="center"><sub>Desktop three-column shell + Dock + bubbles + right panel · <code>assets/demo.html</code></sub></p>

**Mobile · 390×844**

<p align="center">
  <img src="assets/preview/mobile-light.png" width="29%" alt="Mobile main chat light demo">
  &nbsp;
  <img src="assets/preview/mobile-dark.png" width="29%" alt="Mobile main chat dark demo">
</p>

<p align="center"><sub>Mobile main chat · light / dark · <code>assets/demo-mobile.html</code></sub></p>

<p align="center">
  <img src="assets/preview/mobile-routes.png" width="84%" alt="Mobile route demo: feed, ideas and goals pages">
</p>

<p align="center"><sub>Mobile routes: <code>/feed</code>, <code>/ideas</code>, <code>/goals</code> · <code>assets/demo-mobile-routes.html</code></sub></p>

## Support scope

| Area | What is covered |
| --- | --- |
| Web desktop | 72px Dock, 280px conversation sidebar, chat stream, composer, right persona/task panel, side-chat/message menus/invite sheets |
| Windows desktop (6.22 baseline, 6.33 key-diff) | WinUI 3 + WebView2 shell: 78px Dock, `windowControlsTopInset` top inset (native injection, fallbacks 28px full-app / 56px thread), local Optimistic AI VF / Optimistic Mono VF font variables, first-frame system theme, mobile breakpoints disabled under `data-hatch-windows-app`, 150ms full-screen scrim / quick-search scrim, `min-w-0` settings pane; 6.33 review adds Dock semantic linear Lottie, three-state theme and native titlebar/window background bridge |
| Mobile main UI | 60px top bar, chat stream, 58px composer pill, 52px bottom tab bar, left drawer, bottom sheets and status sheet |
| Mobile routes | `/feed`, `/ideas`, `/goals`, `/library/artifacts` |
| Secondary pages and sheets | Settings root + 11 subpages; library spaces/files/images/videos/podcasts/system files and space details; space menu, goal options, feed editor, feed item options, idea menu/details; side-chat options, message menu, conversation actions menu, etc. |
| Theming | Light theme fully measured; dark theme covers main chat, four route pages, first-batch sheets and key secondary screens (settings subpages, library, goals/feed/ideas). Unmeasured screens are derived from the same semantic tokens and marked D |
| Motion | Standard/enter/strong curves, menu spring curve, route header scroll shrink, bottom sheet 500ms open / 300ms close, drawer 500/300ms, 3.1s goal pulse, Dock semantic linear Lottie, reduced-motion fallbacks |
| Copy and overflow | Single-line buttons, Chinese 2–6 chars / English 1–3 words (hard limits 8 chars / 4 words), `.muse-btn--wrap` explicit two-line exception, no primary CTA truncation, title/error/empty-state rules, touch targets and i18n fallbacks; `scripts/check_content_rules.py` enforces them |
| Accessibility and states | Focus traps, Esc close, focus return, menu keyboard paths, chat `aria-live` strategy, ARIA states, contrast audit, reduced motion, and state matrices for loading/error/empty/long copy/RTL — see [`references/accessibility.md`](references/accessibility.md) and [`references/states.md`](references/states.md) |

Per-screen coverage, evidence grades and gaps: [`references/coverage.md`](references/coverage.md). Grade definitions, version matrix and collection method: [`references/evidence.md`](references/evidence.md).

Measurement environment: 2026-12-15/16 Windows Chrome authenticated session + DevTools device emulation `390×844`, DPR 2, touch, iPhone UA (mobile is **not** real iOS/Android hardware). Dark data was measured by forcing `.dark` on the live page, covering key screens only; unmeasured dark secondary screens are token-derived. Web desktop light data comes from rendered DOM and stylesheets; Windows baseline comes from static analysis of `Facebook.Muse_6.22.0.0_x64__8xx8rvfyw5nnt` (`Embed\hatch\index.html`, font directory, i18n, `Muse.Root/Core/Auth` assemblies), with a 2026-12-19 key-diff check of `Facebook.Muse_6.33.100.0_x64__8xx8rvfyw5nnt`. Raw snapshots are not committed; preview images are static demo renders.

## Quick start

### 1. Install as an Agent Skill

Place the repository in your agent's user-level skills directory. Example for Claude Code:

```bash
git clone https://github.com/saul-dsh/muse-ai-ui.git ~/.claude/skills/muse-ai-ui
```

Other skill-aware agents may use a different directory or trigger format; only Claude Code's path is documented here as an example. Once installed, describe the task directly:

- "Use the `muse-ai-ui` skill to recreate a Muse-style desktop chat shell."
- "Build a Muse for Windows style 78px Dock and custom titlebar shell using `windows-app.md` and `muse-windows.css`."
- "Build a 390×844 settings bottom sheet using the `muse-ai-ui` mobile spec, dark-mode compatible."
- "Restyle this page into a Muse-style UI using the `muse-ai-ui` tokens and component dimensions."

### 2. Use the CSS

**Single-file bundle (recommended for generated pages)**:

```html
<link rel="stylesheet" href="dist/muse-ai-ui.min.css">
```

**Pinned CDN URL (do not use `@main` in production)**:

```html
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/saul-dsh/muse-ai-ui@v0.1.0/dist/muse-ai-ui.min.css">
```

Replace `v0.1.0` with a released tag when upgrading; see [`CHANGELOG.md`](CHANGELOG.md). The readable combined bundle is `dist/muse-ai-ui.css`.

**Or load the source layers separately**:

```html
<link rel="stylesheet" href="assets/muse-tokens.css">
<link rel="stylesheet" href="assets/muse-kit.css">
<link rel="stylesheet" href="assets/muse-windows.css"> <!-- Windows desktop shell only -->
```

Light is the default; add `.dark` (or `data-theme="dark"`) on `<html>` or any ancestor to switch themes. For the Windows desktop shell, add `data-hatch-windows-app` and `data-hatch-windows-host` on `<html>` before first paint.

Minimal example:

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <link rel="stylesheet" href="dist/muse-ai-ui.min.css">
</head>
<body class="muse">
  <button class="muse-btn muse-btn--primary">New chat</button>
  <div class="muse-bubble muse-bubble--agent">Your tasks for today are organized.</div>
</body>
</html>
```

### 3. Check copy, accessibility names and generated files

```bash
python scripts/sync_tokens.py --check
python scripts/build_dist.py --check
python scripts/check_content_rules.py assets/ path/to/page.html
python scripts/check_content_rules.py assets/ --json
python -m unittest discover -s tests -v
```

All scripts require Python 3.9+ and use only the standard library (CI runs 3.9/3.11/3.13).

- `scripts/sync_tokens.py` — generates `assets/muse-tokens.css`, the core token tables in `README.md` and `README.zh-CN.md`, and tables in `references/tokens.md` from `tokens/tokens.json`; `--check` exits 1 on drift, 2 on invalid input.
- `scripts/build_dist.py` — bundles `assets/muse-tokens.css`, `assets/muse-kit.css` and `assets/muse-windows.css` into `dist/muse-ai-ui.css` and `dist/muse-ai-ui.min.css`; `--check` exits 1 on drift.
- `scripts/check_content_rules.py` — checks `<button>`, `role="button"`, `input[type=button|submit|reset]` for `<br>`, visible copy length (hidden/.sr-only text excluded) and trailing punctuation; checks accessible names (icon-only buttons need `aria-label` or non-empty resolvable `aria-labelledby`, `title` no longer accepted), dangling `aria-labelledby` references, image/`input[type=image]` `alt`, primary CTA truncation (`.muse-btn--primary`, `.muse-invite__cta` and descendants, including `.muse-clamp-2/4`), inline `white-space: normal` without `.muse-btn--wrap`, and `.muse-btn` final CSS `white-space` after cascade/`!important`.
- Exit codes: `0` no effective error, `1` errors found, `2` invalid input (missing path, unsupported extension or no checkable files). JSON output includes `schema_version: "2.0"`, `tool`, `ok`, `invalid_inputs`, `exempted` and per-item `results`. Reasonable exceptions use same-line comments with a reason and remain listed in the report:

```html
<button class="muse-btn">Fixed brand label <!-- muse-check-ignore: BUTTON_LABEL_LONG | brand-fixed copy --></button>
```

```css
.muse-btn { white-space: normal; } /* muse-check-ignore: CSS_NOWRAP | counter-example demo */
```

Full rule documentation: [`references/content-rules.md`](references/content-rules.md) §6.

## Core tokens

<!-- TOKENS:core:start — generated from tokens/tokens.json -->

| Token | Light | Dark |
| --- | --- | --- |
| Page background · `--bg-primary` | `#fcfcfc` | `#181819` |
| Secondary background · `--bg-secondary` | `#f3f4f5` | `#181819` |
| Secondary fill · `--fill-secondary` | `#f3f4f5` | `#28292b` |
| Primary text · `--text-primary` | `#111112` | `#fff` |
| Secondary text · `--text-secondary` | `#00040996` | `#f2f7ff87` |
| Primary action blue · `--hatch-primary-action-background` | `#0064d4` | `#1793ff` |
| Destructive red · `--text-destructive` | `#c01f37` | `#fa4758` |
| Assistant bubble · `--hatch-agent-bubble-bg` | `#e9eaeb` | `#1f1f20` |
| User bubble · `--chat-user-bubble` | `#cbe5ff` | `#0074e8` |

<!-- TOKENS:core:end -->

More tokens, component sizes and motion parameters live in [`references/tokens.md`](references/tokens.md), [`references/components.md`](references/components.md) and [`references/motion.md`](references/motion.md). Edit only `tokens/tokens.json`, then run `python scripts/sync_tokens.py` and `python scripts/build_dist.py`; CI checks both for drift.

## Repository layout

```text
muse-ai-ui/
├── SKILL.md                    # Agent entry: file map, 30s cheatsheet, design lines, steps, checklist
├── README.md                   # English README (this file)
├── README.zh-CN.md             # 简体中文 README
├── index.html                  # GitHub Pages gallery (links to demos, tokens, quick start)
├── NOTICE.md                   # Unofficial status, trademark and asset boundaries
├── CONTRIBUTING.md             # Collection, redaction, review and PR workflow
├── CHANGELOG.md                # Version history
├── tokens/
│   └── tokens.json             # Single source of truth: palettes, semantic tokens, dark overrides, type scale
├── references/
│   ├── tokens.md               # Colors, type, radius, spacing, shadows, dark theme, Windows token diffs
│   ├── evidence.md             # Evidence grades A/B/C/D/P, collection method, version matrix, limits
│   ├── coverage.md             # Per-screen coverage matrix, gaps and evidence grades
│   ├── accessibility.md        # Focus management, live regions, ARIA, contrast gaps, reduced motion
│   ├── states.md               # Component state matrix: interaction/disabled/loading/error/empty/RTL
│   ├── mobile-device-checklist.md # Real-device checklist (iOS Safari / Android Chrome: untested)
│   ├── app-layout.md           # Desktop shell and right task panel layout
│   ├── windows-app.md          # Windows shell: Dock, titlebar inset, fonts, bridges, 6.33 review
│   ├── components.md           # Buttons, inputs, bubbles, segmented control, task rows, Dock icons
│   ├── content-rules.md        # Copy, button wrapping, truncation, touch targets, i18n
│   ├── motion.md               # Durations, easing, keyframes, scroll motion, Dock Lottie, reduced motion
│   ├── mobile.md               # Mobile shell, chat stream, composer, tab bar, drawer, sheets
│   ├── mobile-routes.md        # Four route pages, 11 settings subpages, library views and sheets
│   └── landing.md              # Marketing landing page and login panel
├── assets/
│   ├── muse-tokens.css         # Generated light/dark tokens (do not edit by hand)
│   ├── muse-kit.css            # .muse-* component classes and copy/overflow helpers
│   ├── muse-windows.css        # Windows desktop layer: 78px Dock, titlebar inset, custom titlebar
│   ├── demo.html               # Desktop static demo
│   ├── demo-mobile.html        # Mobile main chat static demo
│   ├── demo-mobile-routes.html # Mobile routes and sheets static demo
│   ├── NOTICE.md               # Asset usage boundaries for assets/ and previews
│   └── preview/                # README preview images and social preview card
├── dist/
│   ├── muse-ai-ui.css          # Combined readable bundle (generated)
│   └── muse-ai-ui.min.css      # Combined minified bundle (generated)
├── scripts/
│   ├── sync_tokens.py          # Generate CSS/README/doc tables from tokens.json and check drift
│   ├── build_dist.py           # Bundle assets/*.css into dist and check drift
│   └── check_content_rules.py  # Content/accessible-name/truncation/image alt/CSS cascade checker
├── tests/
│   ├── fixtures/               # Valid, violating, CSS override and exemption fixtures
│   ├── test_check_content_rules.py
│   ├── test_sync_tokens.py
│   ├── test_build_dist.py      # Bundle generation, minifier and drift tests
│   └── test_docs_links.py      # Links, evidence banners, coverage/states/accessibility structures
├── .github/
│   ├── workflows/ci.yml        # Python 3.9/3.11/3.13: token drift + dist drift + demo check + tests
│   ├── workflows/pages.yml     # Deploy the gallery and demos to GitHub Pages
│   ├── ISSUE_TEMPLATE/         # Version diff / missed rule / doc error / new component forms
│   └── pull_request_template.md
├── LICENSE
```

## Which reference to read

| You are… | Read first |
| --- | --- |
| Checking where a claim comes from, evidence grade, method or gaps | [`references/evidence.md`](references/evidence.md) + [`references/coverage.md`](references/coverage.md) |
| Handling keyboard focus, dialog focus traps, Esc, focus return, `aria-live`, ARIA, contrast, reduced motion | [`references/accessibility.md`](references/accessibility.md) |
| Filling in loading / error / empty / long copy / mixed-language / RTL states | [`references/states.md`](references/states.md) |
| Running real-device checks on iOS Safari / Android Chrome | [`references/mobile-device-checklist.md`](references/mobile-device-checklist.md) |
| Starting any Agent task | [`SKILL.md`](SKILL.md) |
| Getting colors, type, radius, shadows, spacing | [`references/tokens.md`](references/tokens.md) |
| Building the desktop shell (Dock, sidebar, chat column, right panel, composer) | [`references/app-layout.md`](references/app-layout.md) |
| Building the Windows desktop shell (WinUI/Electron/Tauri titlebar, 78px Dock, inset, fonts) | [`references/windows-app.md`](references/windows-app.md) + [`assets/muse-windows.css`](assets/muse-windows.css) |
| Styling buttons, inputs, bubbles, segmented controls, task rows, Dock icons | [`references/components.md`](references/components.md) |
| Writing button/title/toast/error/dialog copy or handling wrapping/truncation | [`references/content-rules.md`](references/content-rules.md) |
| Looking up durations, easing, keyframes, Dock Lottie | [`references/motion.md`](references/motion.md) |
| Building mobile shell, chat stream, composer pill, tab bar, drawer, sheets | [`references/mobile.md`](references/mobile.md) |
| Building mobile routes, settings subpages, library views and secondary sheets | [`references/mobile-routes.md`](references/mobile-routes.md) |
| Building a marketing landing page or login panel | [`references/landing.md`](references/landing.md) |

## Copy and button hard rules

- **Buttons state the action**: single line by default; Chinese target 2–6 characters, English target 1–3 words; hard limits 8 characters / 4 words. Shorten the label or move explanation to supporting text first.
- **Two lines only by explicit exception**: never use `<br>` or natural wrapping inside buttons; when two lines are truly needed, add `.muse-btn--wrap` with `min-height` and vertical padding instead of a fixed height clip.
- **Never truncate the primary CTA**: use `.muse-truncate` or `.muse-clamp-2/4` for secondary text only.
- **Accessibility constraints**: icon-only buttons need accessible names (`aria-label` or resolvable non-empty `aria-labelledby`); touch targets must be at least 44×44px (visual size may stay 24/28/32/36px); dialog focus traps, Esc close, focus return, chat `aria-live` strategy and contrast limits are documented in [`references/accessibility.md`](references/accessibility.md).

| Avoid | Prefer |
| --- | --- |
| "Confirm and continue to the next step" | "Continue", with context in body/supporting text |
| Forcing two lines with `<br>` | Shorten to one line; only use `.muse-btn--wrap` when truly needed |
| Truncating the primary CTA with an ellipsis | Keep the primary CTA complete; truncate supporting info |
| Icon-only button without an accessible name | Add `aria-label="Close"` and enlarge the hit area as needed |

## Windows desktop specifics

- **Layout**: 78px Dock, 72px top slot inset (blank, no logo), vertically centered middle group, bottom utility group pinned to bottom; `data-hatch-windows-app` disables mobile breakpoints and keeps the desktop three-column layout even below 768px.
- **Titlebar**: WinUI 3 `AppWindowTitleBar` custom-drawn; the top inset reads `windowControlsTopInset` (native injection, fallback 28px full-app / 56px thread) and feeds the Dock track, standalone/full-screen heights and overlay offsets.
- **Fonts**: Windows host-only `Optimistic AI VF` and `Optimistic Mono VF`; font files are **not** in this repository — missing fonts fall back through the same CSS variables to `system-ui` / `ui-monospace`.
- **Theme**: first frame follows system `prefers-color-scheme`, supports `system` / `light` / `dark` and listens for system changes; in-app and system changes sync the titlebar and window background through the native bridge; fixed light/dark preferences are not overwritten by system callbacks.
- **Motion**: full-screen scrim / quick-search scrim fixed at 150ms; 6.33 Dock system icons use semantic linear Lottie micro-animations (60fps, ~0.85–1.08s, triggered by entering the row/focus, not interrupted mid-play).

Implementation steps, native bridge fields and checklist: [`references/windows-app.md`](references/windows-app.md).

## Stability and versioning promise

- **Stable public surface**: `.muse-*` classes present in `assets/muse-kit.css` and `assets/muse-windows.css` (for example `.muse`, `.muse-btn`, `.muse-btn--primary`, `.muse-btn--ghost`, `.muse-iconbtn`, `.muse-input`, `.muse-composer`, `.muse-bubble`, `.muse-row`, `.muse-seg`, `.muse-dock`, `.muse-topbar`, `.muse-tabbar`, `.muse-sheet`, `.muse-listcell`, `.muse-route__*`, `.muse-lib-*`, `.muse-dock--windows`) and CSS custom properties defined in `tokens/tokens.json` are the supported API. Breaking renames happen only in a major release after 1.0, or in a `0.x` minor release before 1.0, and are listed in [`CHANGELOG.md`](CHANGELOG.md).
- **Additive by default**: new variants and new tokens are added in minor versions. Token values may be corrected when evidence changes (A/B-grade re-measurement or documented contradiction); value changes are noted in the changelog and reflected in evidence docs.
- **Internal / unstable**: helper classes without the `.muse-` prefix, demo-only markup, `data-*` hooks used by demos, and exact HTML structure inside `assets/demo*.html` are not API and may change without notice.
- **Generated files**: `assets/muse-tokens.css`, `dist/muse-ai-ui.css`, `dist/muse-ai-ui.min.css` and the marked token tables in the READMEs and `references/tokens.md` are generated. Do not edit them by hand; edit `tokens/tokens.json` or `assets/muse-kit.css` / `assets/muse-windows.css` and regenerate.
- **Pin a tag**: use a release tag (`@v0.1.0`) for CDN or cloned production references, not `@main`.

## Known boundaries

- Per-screen coverage, evidence grades and the full gap list: [`references/coverage.md`](references/coverage.md) and [`references/evidence.md`](references/evidence.md). This section is only a summary.
- Mobile numbers come from Chromium 390×844 device emulation, not iOS Safari / Android Chrome real devices; native mobile apps are out of scope. Safe-area and soft-keyboard notes are `env()` math and simulated conclusions. Real-device columns, steps and blank records live in [`references/mobile-device-checklist.md`](references/mobile-device-checklist.md) and currently read "untested" for both platforms.
- Windows numbers come from a `Facebook.Muse_6.22.0.0` MSIX static baseline plus a `6.33.100.0` key-diff review (static source, see [`windows-app.md` §13](references/windows-app.md#6-33-recheck)), not logged-in screenshots or a full 6.33 re-capture. Native WinUI login/onboarding/error-recovery pages are outside the Web Hatch token system. Optimistic font files and Meta icon assets are not distributed; bring your own or rely on system fallbacks. Details: [`references/windows-app.md`](references/windows-app.md) §12.
- Dark data was mainly measured by forcing `.dark` on live pages and covers key screens only; unmeasured dark secondary screens are token-derived and do not represent the full settings-menu persistence and system-theme-listener path.
- Not covered: settings "Sign out" confirmation sheet (intentionally not clicked to preserve login state); browser permission pickers; connector authorization flows; creation flows other than "Create space"; image-tile context menu; post-execution state of "Move to library"; goal category chat prefill; feed card link/image full-screen pages; hover/active/pressed transition frames; runtime keyboard-focus management and reduced-motion behavior; non-Chinese UI copy differences. State rules were added in [`references/states.md`](references/states.md) and focus/live-region/contrast rules in [`references/accessibility.md`](references/accessibility.md), but runtime focus traps, Esc, focus return, screen-reader announcements and multi-width rendering still await browser automation.
- Contrast values are hand-calculated from sRGB relative luminance: light tertiary/quaternary text, dark tertiary text and dark primary-button white text (`#fff` on `#1793ff`, about 3.16:1) do not meet WCAG 2.2 AA normal-text 4.5:1; tertiary/quaternary text is restricted to placeholders/non-critical hints, and the dark primary-button fix is documented in [`references/accessibility.md`](references/accessibility.md) §6.
- This is a snapshot from 2026-12-15/16 with a Windows 6.33 key-diff check on 2026-12-19. If muse.ai changes later, update against the live product.
- `references/content-rules.md` is evidence grade P (project rules), not a transcript of original product copy; the default single-line button route and `.muse-btn--wrap` exception are project constraints.
- Dates, percentages, device names, assistant names and service domains in `{...}` are redacted placeholders. Raw collection snapshots are not in the repo and contain no account credentials, cookies or personal data; preview images are static demo renders, not production screenshots.

## Contributing

Issues and PRs are welcome: new page/sheet measurements, Muse version diffs, more static demos and checker improvements. Use the issue forms under `.github/ISSUE_TEMPLATE/` and read [`CONTRIBUTING.md`](CONTRIBUTING.md) before opening a PR (collection environment, redaction and evidence review are described there). Example:

```bash
python scripts/sync_tokens.py --check
python scripts/build_dist.py --check
python scripts/check_content_rules.py assets/
python -m unittest discover -s tests -v
```

For token changes, edit `tokens/tokens.json` and run `python scripts/sync_tokens.py`; for CSS component changes, run `python scripts/build_dist.py`; do not hand-edit generated files. In the PR, include collection version, environment, reproduction path and checker output. Script rule changes require updating `tests/` and `references/content-rules.md` §6; new or re-measured screens require evidence grades in `references/evidence.md` and an update to `references/coverage.md`.

## License and legal

- Documentation, CSS and demo code: MIT License (see [`LICENSE`](LICENSE)).
- **Not official**: this project is not affiliated with, sponsored by or endorsed by Meta or muse.ai. The names "muse.ai", "Muse" and any associated marks belong to their respective owners; the MIT license does not grant rights to brand assets.
- **No brand assets redistributed**: fonts, icons, Lottie source files, logos, production screenshots and raw account data are not included. See [`NOTICE.md`](NOTICE.md) and [`assets/NOTICE.md`](assets/NOTICE.md). The 2026-12-19 Windows review is static analysis for compatibility reference only.
- If you are a rights holder and believe something in this repository exceeds fair reference, open an issue or contact the maintainer so it can be removed promptly.

README layout is inspired by the community [Best-README-Template](https://github.com/othneildrew/Best-README-Template), [Standard Readme](https://github.com/richardlitt/standard-readme), [VitePress](https://vitepress.dev/) and [Starlight](https://starlight.astro.build/).