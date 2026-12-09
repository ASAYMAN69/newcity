# Completion — sheet DialogTitle micro-fix

- Branch: `fix/sheet-title` (off master d300a4b, PR #7 merged)
- PR: https://github.com/ASAYMAN69/newcity/pull/8
- Status: DONE. Build PASS, typecheck 52 baseline, mobile sheet smoke 0 console errors.

## Change (only file: `src/components/header.tsx`)

- Imported `SheetTitle` and `SheetDescription` from `./ui/sheet` (already exported there; Radix Dialog primitives underneath).
- Rendered `<SheetTitle className="sr-only">Menu</SheetTitle>` and `<SheetDescription className="sr-only">Site navigation</SheetDescription>` as the first children of `SheetContent` in the mobile navigation sheet. Both are screen-reader-only: zero visual change (verified by screenshot). The description additionally pre-empts Radix's `aria-describedby` warning.

No copy, data, styles (beyond the sr-only utility already used in this file), routes, or other files touched.

## Evidence

- `npm run typecheck`: 52 errors = unchanged baseline.
- `npm run build` (foreground): PASS.
- Playwright mobile smoke (390×844, production build on :9106, `/rentals`): clicked "Open menu", sheet opened (nav visible), captured screenshot `/tmp/opencode/sheet-fix/mobile-sheet-open.png` (viewed: identical sheet anatomy/logo/links, no visible title), pressed Escape. Console listener captured **0 errors and 0 warnings** for the whole session (previously the DialogTitle error fired on open).
