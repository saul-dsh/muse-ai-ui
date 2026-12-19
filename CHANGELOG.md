# Changelog

All notable changes to this project are documented here. Versions use semantic versioning for the shipping API (`.muse-*` classes, CSS custom properties, reference docs and scripts); pre-1.0 minor versions may contain breaking changes. See the stability promise in `README.md`.

## [0.1.0] — 2026-12-19

First tagged baseline of the trusted, testable `muse-ai-ui` reference.

### Added

- `tokens/tokens.json` as the single source of truth for design tokens, with `scripts/sync_tokens.py` generating `assets/muse-tokens.css`, core token tables in `README.md` / `README.zh-CN.md`, and generated tables in `references/tokens.md`; `--check` verifies drift.
- `scripts/build_dist.py` bundling `assets/muse-tokens.css`, `assets/muse-kit.css` and `assets/muse-windows.css` into `dist/muse-ai-ui.css` and `dist/muse-ai-ui.min.css`; `--check` verifies drift.
- `references/evidence.md` with evidence grades A/B/C/D/P, collection/version matrix and methodology limits; `references/coverage.md` with a 20-row per-screen coverage matrix and gap list.
- `references/accessibility.md` (focus traps, Esc close, focus return, ARIA states, chat live-region strategy, contrast audit, reduced motion, Windows UIA/high-contrast notes) and `references/states.md` (component state matrix covering default/hover/active/focus/disabled/loading/error/empty/long copy/i18n/RTL/reduced motion).
- `references/mobile-device-checklist.md` with separate Chromium simulation / iOS Safari / Android Chrome columns, record templates, execution steps and backfill rules; real-device columns are explicitly marked untested.
- GitHub Pages gallery (`index.html`, `.github/workflows/pages.yml`) linking all demos, token swatches and quick-start snippets.
- English `README.md` with a Chinese mirror `README.zh-CN.md`; `NOTICE.md`, `assets/NOTICE.md`, `CONTRIBUTING.md`, `CHANGELOG.md`, four issue forms under `.github/ISSUE_TEMPLATE/` and `.github/pull_request_template.md`.
- Test suite: `tests/test_check_content_rules.py` (14 tests), `tests/test_sync_tokens.py` (13 tests, including bilingual README table generation), `tests/test_build_dist.py` (7 tests), `tests/test_docs_links.py` (12 tests, including legal docs, templates, Pages workflow and gallery checks) with fixtures; 46 tests total. GitHub Actions CI runs Python 3.9/3.11/3.13.
- `.muse-sr-only` visually-hidden helper class in `assets/muse-kit.css`.

### Changed

- Content-rule checker rewritten as v2.0.0: explicit invalid-input exit code 2 and JSON `schema_version: "2.0"`, accessible-name checks for all buttons before whitelist copy exemptions, resolvable `aria-labelledby` and dangling-reference errors, image `alt`, `role="button"` / `input[type=button|submit|reset]`, primary-CTA truncation including descendants, CSS cascade/`!important` handling for `.muse-btn` white-space, hidden text excluded from label length, same-line reasoned exemptions reported in output.
- Token corrections from the single-source pass: `--shadow-invite-panel` naming erratum (old docs listed `--shadow-hatch-invite-panel`), dark `--fill-warning` / `--fill-success` added, README core table regenerated with token names, assistant bubble clarified as `--hatch-agent-bubble-bg` (legacy `--chat-agent-bubble` is not used by DOM), deep primary button contrast gap documented (white on `#1793ff` ≈ 3.16:1).
- Windows desktop notes clarified: 6.22 static baseline plus 6.33 key-diff review, not a full re-capture or logged-in screenshot pass.
- README reworked around live preview, quick start, support scope, deployment, stability and legal boundaries.

### Known limitations

- Mobile real-device validation (iOS Safari / Android Chrome) is not done; `references/mobile-device-checklist.md` remains unpopulated.
- Runtime focus traps, Esc close, focus return, screen-reader announcements, reduced-motion behavior and multi-width browser visual regression are documented as P-level requirements but not yet covered by Playwright tests.
- No npm package is published; use tagged CDN paths (`@v0.1.0`) or clone a release tag.
- Coverage gaps listed in `references/coverage.md` (settings sign-out confirmation, permission pickers, connector authorization, deep creation flows, image context menu, etc.) remain open.

[0.1.0]: https://github.com/saul-dsh/muse-ai-ui/releases/tag/v0.1.0