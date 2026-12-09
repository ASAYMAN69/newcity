# Completion — logo integration (favicon + site logo)

- Branch: `feat/logo-integration` (from master 28feb14, PR #5 merged)
- PR: https://github.com/ASAYMAN69/newcity/pull/6
- Commits: cf28c57 (logo.png deletion), 884e791 (assets + component + header/footer), HEAD-correction commit (exact user path data + regenerated favicons), + this completion update
- Status: DONE. Build PASS, typecheck 52 (unchanged baseline), smoke 200s, screenshots viewed by agent.


## Correction applied (HEAD directive): exact user artwork

The reconstruction described below was superseded. HEAD supplied the user's exact path data (viewBox 0 0 512 512: tower `M176 64 H336 V112 H352 V352 H336 V400 H176 V352 H160 V112 H176 Z`, platforms at y400-424 and y448-472, 14 window cutouts + entrance `M232 344 H280 V400 H232 Z`). `src/components/logo-mark.tsx` now uses that path data verbatim as a single `fill="currentColor" fillRule="evenodd"` path, and the favicon assets were regenerated from the same artwork (terracotta `#ab3f21` badge, `rx=112` on the 512 grid for `icon.svg`; full-bleed for the 180px apple icon; ICO 16/32/48/64 via ImageMagick).

Re-verification: foreground `npm run build` PASS; typecheck 52 (unchanged baseline); smoke `/`, `/favicon.ico`, `/icon.svg`, `/apple-icon.png` all 200 with correct content types; screenshots viewed in `/tmp/opencode/logo-exact/` (`header-light.png`, `header-dark.png`, `mobile-dark.png`, `favicon-sizes.png`, `badge-180.png`): the exact tower (window grid + entrance + two platforms) reads clearly in the header at 40px in both themes and as a building glyph at 32px favicon size; at 16px the tower/platforms silhouette remains discernible though individual windows merge (inherent to the detailed supplied artwork at that size).

## Adaptation summary

- **CRITICAL FINDING:** the user-supplied verbatim SVG was NOT in the task file. `AGENTS/TASKS/logo-integration.md` is 991 bytes, one line, containing no `<svg>`; a grep for `<svg`/`tower` across all of `AGENTS/` found nothing but the task line itself, and no supplied tower file exists in repo, `/tmp/opencode` (only an unrelated lucide home probe), or `~/Downloads`. The existing `public/images/logo.png` is the old blue/teal abstract figure mark, not the user's tower.
- **Reconstruction (superseded by HEAD correction above):** the tower was rebuilt from HEAD's precise description (white tower artwork; black cutouts adapted per user instruction to the PR #5 scheme): a stepped high-rise silhouette (setbacks + spire nub) with three rectangular window cutouts and an arched door cutout, `fill-rule="evenodd"` so cutouts are true holes.
- **Favicon:** white tower on terracotta `#ab3f21` (computed from PR #5 light primary token `hsl(13 68% 40%)`) rounded badge (`rx=10.5` on 48 grid); cutouts show badge color through (transparent effect, no black fill). `src/app/icon.svg` replaced (old blue-gradient "N" gone), `src/app/favicon.ico` regenerated with 16/32/48/64 entries (assembled via ImageMagick, verified `im.ico.sizes()` = all four), `src/app/apple-icon.png` regenerated 180×180 full-bleed (rx=0, since iOS masks corners and transparency would render black).
- **Header/footer:** new `src/components/logo-mark.tsx` inline SVG (same path, `fill="currentColor"`, `aria-hidden`), sized `h-10 w-10 text-primary` at both call sites so it themes automatically (terracotta light `#ab3f21` / peach dark via `--primary`). Replaces the 120×40 `logo.png` Image; the old `-ml-8` wordmark offset hack (compensating for baked-in padding in the PNG) removed, leaving mark + gap + wordmark. Wordmark text/style, link targets (`/`), mobile sheet logo, and footer layout otherwise unchanged. Unused `next/image` imports removed from both files.
- **Old asset:** `public/images/logo.png` deleted via `git rm`; grep confirms zero remaining `logo.png` references in `src/` (deck binaries not regenerated; deck scripts had no src refs).
- **Drop-in note:** if HEAD/user supplies the original SVG file, only the `d` attribute in `logo-mark.tsx` and the `TOWER` constant used to generate the favicon assets need swapping; call sites, sizes, and theming are unaffected. Future favicon regeneration: render the badge SVG (48 grid) with cairosvg at 16/32/48/64/180 and pack with ImageMagick.

## Verification evidence

- `npm run typecheck`: 52 errors = pre-existing baseline, unchanged.
- `npm run build` (foreground production): PASS, completed twice (second after bumping the header/footer mark from h-9 to h-10 for presence). Route table unchanged; `/apple-icon.png` and `/icon.svg` conventions present.
- Smoke on production server: `/` 200, `/favicon.ico` 200 `image/x-icon` (body verified MS Windows icon resource, 4 icons), `/icon.svg` 200 `image/svg+xml` (new badge served), `/apple-icon.png` 200 `image/png`, `/rentals` 200, `/planner` 200.
- Screenshots viewed by agent (`/tmp/opencode/logo-shots/`, prototypes `/tmp/opencode/logo-proto/`):
  - Favicon at exact 32px and 16px: white tower with windows/door legible on terracotta badge at both sizes; 32px ICO entry renders identically.
  - Header light + dark (desktop): terracotta tower + "New City" wordmark aligned, no layout shift; dark mark uses lighter peach primary, contrast fine.
  - Full-page home (footer logo visible, correctly themed), mobile light + dark headers: mark centered with wordmark, theme toggle intact.
  - One early rentals screenshot showed the empty state ("Showing 0 of 30") due to screenshot timing before hydration; re-shot with longer wait confirmed "Showing 10 of 30 rentals" — pre-existing client-render timing, logic untouched by this branch.
- Invariance: git diff limited to `src/app/{icon.svg,favicon.ico,apple-icon.png}`, `src/components/{logo-mark.tsx (new),header.tsx,footer.tsx}`, deleted `public/images/logo.png`. Metadata object in `layout.tsx` untouched (file-convention icons); no copy, routes, data, or logic changes.

## Blockers / follow-ups for HEAD

- **Supply the original verbatim SVG** if exact artwork fidelity matters: it never reached the task file. Current mark is a faithful reconstruction from HEAD's description; swapping path data is a 2-file, minutes-long change.
- HEAD: review PR #6, merge, redeploy, browser-check the tab favicon (hard-refresh to bust icon cache).
