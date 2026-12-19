# Contributing to muse-ai-ui

Thanks for helping improve this unofficial Muse-style UI reference. Contributions that add verifiable measurements, close coverage gaps, fix checker bugs or improve docs are welcome.

Before starting, read:

- [`references/evidence.md`](references/evidence.md) — evidence grades A/B/C/D/P, version matrix and methodology limits.
- [`references/coverage.md`](references/coverage.md) — what is measured, partially measured or untested.
- [`references/content-rules.md`](references/content-rules.md) §6 — copy checker rules, exit codes and inline exemptions.
- [`NOTICE.md`](NOTICE.md) and [`assets/NOTICE.md`](assets/NOTICE.md) — legal, trademark, asset and privacy boundaries.

## Ways to contribute

- **New version diff**: Muse changed tokens, layout, components, motion or copy. Use the "New Muse version diff" issue form first if the scope is large.
- **Missed rule / checker bug**: provide a minimal failing HTML/CSS example, the command and JSON output, expected vs actual. Use the "Missed rule" issue form.
- **Coverage**: measure a missing page, sheet, state, theme or platform; update `references/coverage.md` and add a short method note in the relevant reference doc.
- **Static demos**: add or improve `assets/demo*.html` using synthetic placeholder content and generic icons.
- **Docs and accessibility**: fix contradictions, add evidence links, fill the real-device checklist or add automated tests.

## Evidence and collection rules

1. Every measured value, layout rule or motion parameter must state its grade: **A** authenticated rendered measurement, **B** source/style/SSR rule, **C** MSIX static analysis, **D** inference, or **P** project-defined rule. If in doubt, mark D and describe why.
2. Record **date, platform, app/version, browser or emulator, viewport, theme method and selector** for A/B evidence. For C evidence, record package version and file path. "Looks like" is not evidence.
3. Do not promote a conclusion's grade without re-measuring it. If only part of a page was rechecked, update that part and leave the rest at its previous grade and date.
4. Keep simulated and real-device results separate. Chromium device emulation is not iOS Safari or Android Chrome hardware; the real-device columns remain "untested" until someone actually fills them in [`references/mobile-device-checklist.md`](references/mobile-device-checklist.md).
5. Dark-theme data captured by forcing `.dark` must say so; it is not the same as switching through the settings UI. Runtime focus behavior read from source stays B/P until browser tests verify it.
6. If evidence conflicts, prefer: **explicit user requirement > A under the same conditions > B/C source > D inference > P defaults**, and explain the conflict in the PR.

## Redaction and privacy checklist

- Never commit raw authenticated DOM dumps, screenshots, HAR files, cookies, tokens, local-storage data or MSIX binaries.
- Replace account names, emails, avatars, user content, tenant names, service domains and dates with `{...}` placeholders in docs.
- Use the repository's synthetic demo HTML for preview images; crop or re-render if any real avatar, email, username, token or recognizable logo appears.
- Do not redistribute font binaries, icon source files, Lottie JSON, brand logos or official screenshots.
- In issue/PR attachments, attach only sanitized evidence (measurement tables, selector snippets, synthetic screenshots) or link to a private copy for maintainers when necessary.

## Changing tokens, CSS and generated files

- **Tokens**: edit only `tokens/tokens.json`. Run `python scripts/sync_tokens.py` to regenerate `assets/muse-tokens.css`, the marked token tables in both READMEs (`README.md`, `README.zh-CN.md`) and `references/tokens.md`. Then run `python scripts/build_dist.py` to refresh `dist/`.
- **Component / Windows CSS**: edit `assets/muse-kit.css` or `assets/muse-windows.css`, then run `python scripts/build_dist.py`.
- **Never hand-edit generated files**: `assets/muse-tokens.css`, `dist/muse-ai-ui.css`, `dist/muse-ai-ui.min.css` or contents between `TOKENS:*` markers.
- **Theme/token corrections**: update corresponding evidence docs and `CHANGELOG.md`; note any documentation erratum if an old value was wrong.
- **New CSS convention**: use the `.muse-` prefix for supported component API; keep demos' internal markup out of the documented API.

## Changing the content-rule checker

1. Add or update fixtures under `tests/fixtures/` and tests in `tests/test_check_content_rules.py` for both the violating and non-violating case.
2. Keep exit codes and JSON schema stable unless the change is a documented schema version bump: `0` pass, `1` effective errors, `2` invalid input/no files; JSON includes `schema_version`.
3. Update [`references/content-rules.md`](references/content-rules.md) §6 and both README command sections if behavior changes.
4. Inline exemptions stay same-line and require a reason: `<!-- muse-check-ignore: CODE[,CODE] | reason -->` or `/* muse-check-ignore: CODE[,CODE] | reason */`; do not grow whitelist sets to hide valid cases.
5. Run the checker against `assets/` and the test suite before opening a PR.

## Adding or editing docs

- Reference docs in `references/` start with an evidence-grade banner blockquote linking `evidence.md` (and relevant docs).
- Keep the task → file table in `SKILL.md` and the reference tables in `README.md` / `README.zh-CN.md` in sync when adding a reference file.
- Update `references/coverage.md` when covering a new screen/state or discovering a gap; do not mark `✅` without a recorded method and date.
- Update `CHANGELOG.md` for user-visible changes; pin release tags for production CDN references.

## Adding a page or sheet to the coverage matrix

1. Add or update a row in `references/coverage.md` with platform, default, dark, expanded, keyboard focus, reduced-motion, date, evidence link and grade.
2. Explain what was actually measured vs derived in the linked reference doc.
3. For mobile, do not claim real-device success until `references/mobile-device-checklist.md` is filled with device/OS/browser/date/result.

## Local checks

Run these before every PR (Python 3.9+, standard library only):

```bash
python scripts/sync_tokens.py --check
python scripts/build_dist.py --check
python scripts/check_content_rules.py assets/ --json
python -m unittest discover -s tests -v
```

CI runs the same checks on Python 3.9/3.11/3.13. A PR that changes rules or docs must keep CI green.

## Pull request process

- Keep PRs focused: one theme per PR (checker fix, token update, docs, demo, CI).
- Fill in `.github/pull_request_template.md`: collection version, environment, evidence grade, evidence links, changed files and command output.
- Confirm no secrets, personal data, brand fonts, icons, Lottie sources or official screenshots are included.
- Keep generated artifacts regenerated (do not hand-edit them).
- Maintainers review evidence quality and scope; be ready to downgrade an evidence grade or move unverified claims to "known boundaries".
- Be respectful and precise in reviews; separate facts, inference and personal opinion.

## License of contributions

By contributing, you agree that original documentation, CSS, demo code and scripts you add are released under the repository's MIT License (see `LICENSE`), and that you have the right to submit them. Do not contribute third-party brand assets or material you cannot license.