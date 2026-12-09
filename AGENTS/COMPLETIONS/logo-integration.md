# Completion — logo integration (favicon + site logo)

- Branch: `feat/logo-integration` (from master 28feb14, PR #5 merged)
- PR: https://github.com/ASAYMAN69/newcity/pull/6
- Commits: cf28c57 (logo.png deletion), 884e791 (assets + component + header/footer), + this completion commit
- Status: DONE. Build PASS, typecheck 52 (unchanged baseline), smoke 200s, screenshots viewed by agent.

## Adaptation summary

- **CRITICAL FINDING:** the user-supplied verbatim SVG was NOT in the task file. `AGENTS/TASKS/logo-integration.md` is 991 bytes, one line, containing no `<svg>`; a grep for `<svg`/`tower` across all of `AGENTS/` found nothing but the task line itself, and no supplied tower file exists in repo, `/tmp/opencode` (only an unrelated lucide home probe), or `~/Downloads`. The existing `public/images/logo.png` is the old blue/teal abstract figure mark, not the user's tower.
- **Reconstruction:** the tower was rebuilt from HEAD's precise description (white tower artwork; black cutouts adapted per user instruction to the PR #5 scheme): a stepped high-rise silhouette (setbacks + spire nub) with three rectangular window cutouts and an arched door cutout, `fill-rule="evenodd"` so cutouts are true holes.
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
