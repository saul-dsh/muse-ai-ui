# NOTICE — name, trademark and asset boundaries

This repository is an **unofficial** reference project. It is not affiliated with, sponsored by, endorsed by, or approved by Meta Platforms, Inc. or muse.ai.

## What this project is

`muse-ai-ui` documents observable UI tokens, layout dimensions, component classes, motion parameters and copy constraints of the Muse (muse.ai) Web, Windows desktop and mobile Web interfaces for interoperability, learning and design-reference purposes. Evidence is graded in [`references/evidence.md`](references/evidence.md): A (authenticated rendered measurements), B (source/style rules), C (static analysis of an installed Windows MSIX package), D (inference) and P (project-defined rules).

The Windows 6.22/6.33 notes come from static inspection of a locally installed package (`Embed\hatch\index.html`, font metadata, i18n, manifest and readable strings in `Muse.Root/Core/Auth` assemblies). The package binaries, application code, font files, icon files and Lottie source files are **not** copied into or redistributed by this repository. Static analysis is limited to compatibility reference: measured values, class names, structural rules and methodology notes.

## Names and marks

- "muse.ai", "Muse", "Meta" and any associated names, logos, icons and trade dress belong to their respective owners.
- "muse-ai-ui" is a descriptive project name for this unofficial UI reference and does not claim official status, sponsorship or endorsement. The `.muse-*` CSS class prefix is this repository's own CSS API namespace, not a claim to any official namespace.
- The MIT License in [`LICENSE`](LICENSE) applies only to original documentation, CSS, demo code and scripts authored in this repository. It does **not** grant any right to third-party names, trademarks, fonts, icons, Lottie files, logos, screenshots, interface designs or other brand assets.
- Do not use this repository or derived output to impersonate the official Muse product, to imply endorsement, or to redistribute brand assets you do not have rights to use.

## What is not in this repository

- No Optimistic AI VF / Optimistic Mono VF font binaries, icon source files, Lottie JSON sources, brand logos or product screenshots.
- No raw authenticated DOM snapshots, cookies, tokens, local storage exports, account names, emails, avatars or conversation content. `assets/preview/*.png` are rendered from this repository's own static demo HTML with synthetic placeholder content.
- No MSIX package binaries or extracted Meta application code.

`assets/muse-windows.css` mentions font-family names (`"Optimistic AI VF"`, `"Optimistic Mono VF"`) only as optional CSS font names with system fallbacks. Supply your own properly licensed fonts if you want those faces; the repository ships none.

## Privacy and redaction

All dates, percentages, device names, assistant names and service domains written as `{...}` are redacted placeholders. When contributing, follow [`CONTRIBUTING.md`](CONTRIBUTING.md): never attach real account screenshots, raw DOM dumps or personal data. Use the synthetic demo pages in `assets/` for preview images.

## Removal requests and contact

If you are a rights holder and believe a portion of this repository exceeds reasonable reference use, please open an issue or contact the maintainer through the repository (`https://github.com/saul-dsh/muse-ai-ui`) so the material can be reviewed and removed or adjusted promptly. See also [`assets/NOTICE.md`](assets/NOTICE.md).