# Assets notice

This folder contains only repository-authored or repository-generated files:

- `muse-tokens.css` — generated from `tokens/tokens.json` by `scripts/sync_tokens.py`; do not edit by hand.
- `muse-kit.css`, `muse-windows.css` — component and Windows shell styles translated from measured rules.
- `demo.html`, `demo-mobile.html`, `demo-mobile-routes.html` — static demos using synthetic placeholder copy and generic inline SVG icons.
- `preview/*.png` — preview images rendered from the static demos above for README and social preview; not official screenshots.
- `NOTICE.md` — this notice.

## Boundaries

- **No brand assets**: no font files (Optimistic AI VF / Optimistic Mono VF are referenced by CSS family name only, with system fallbacks), no icon packs, no Lottie source files, no logos, no official imagery.
- **No personal data**: demos and previews must not contain real account names, avatars, emails, conversation content, tokens or cookies. All visible content is synthetic placeholder text or redacted `{...}` values.
- **Unofficial**: this asset folder is not affiliated with or endorsed by Meta or muse.ai. See the root [`NOTICE.md`](../NOTICE.md) and [`LICENSE`](../LICENSE).

## When regenerating previews

1. Render from `assets/demo*.html` (or the local Pages `index.html` for the gallery) with a clean profile.
2. Check the image for real usernames, avatars, email addresses, API keys, URLs with tokens, or recognizable brand logos before committing.
3. Keep preview dimensions consistent with the README layout: desktop 1440×900, mobile 390×844, hero 1600×560, social preview 1280×640.
4. Do not add official product screenshots or downloaded marketing images.