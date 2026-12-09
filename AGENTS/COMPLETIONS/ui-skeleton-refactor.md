# Completion — Skeleton v3 structural refactor

- Branch: `feat/ui-skeleton-refactor` (off master e5dd4a7 = PR #5 + PR #6 merged)
- PR: https://github.com/ASAYMAN69/newcity/pull/7
- Commit: 83ee62a (code + DESIGN.md Skeleton v3) + this completion commit
- Status: DONE. Foreground build PASS (18 routes, run twice), typecheck 52 baseline unchanged, all routes smoke 200, joint screenshots viewed, copy audit clean.

## Process

Impeccable reloaded + context loader run (PRODUCT.md/DESIGN.md consumed, register brand). Skeleton v3 plan was written into DESIGN.md before any page code, then foundations → shell components → templates → card base → migrations → audit/polish pass. All builds ran in the foreground shell with long timeouts; no background jobs were left running (dev servers used for screenshots were killed after use).

## Per-area before → after

### Foundation systems
- Tailwind theme gained: fluid type tokens (`text-display`, `text-h-page`, `text-h-section`, `text-h-card`, `text-price`, `text-eyebrow`), spacing tiers (`section`, `section-sm`, `section-lg` clamps), shell widths (`max-w-shell-narrow/default/wide` = 44/68/80rem), motion tokens (`ease-expo`, `duration-motion/-fast/-slow`).
- `globals.css` gained `.surface-raised/.surface-inset/.surface-brand` component tiers (flat bordered surfaces; note `.surface-brand` is for plain elements — on shadcn `Card` the equivalent utilities are used because the utilities layer wins over components, caught in screenshot review, see Evidence).
- ui primitives token pass only (Radix behaviour untouched): Button default/sm/icon heights to 44px, lg to 48px, motion-fast/expo transition; Input and SelectTrigger to `h-11`; CardTitle now defaults to `text-h-card`.

### Layout shell
- New `src/components/layout/page-container.tsx` (narrow/default/wide/full + page spacing tier) replaces every per-page container div.
- New `section.tsx`: `Section` (tier base/inset/brand × spacing sm/md/lg/none × container variant) and `SectionHeader` (title/description/actions slots, `as=h1|h2`, 65ch description cap).
- Header rebuilt as a CSS-grid shell on `PageContainer wide` (desktop `auto 1fr auto` with nav+actions grouped right exactly as before visually; mobile `2.5rem 1fr 2.5rem`); all links, dropdowns, sheet content and behaviour verbatim. Footer rebuilt on `PageContainer wide` + 12-col grid (4/3/2/3), `surface-inset` band, footer link class deduped into one const (×8 → ×1).
- Legacy hacks removed: home page `min-h-[calc(100vh-4rem)] space-y-16 px-4 py-10...` wrapper; double-nested `max-w-7xl` constraints in list sections; `-mx-4`/`-mx-2` sticky-bar offsets; reviews `yellow-500` stars (now accent via `StarRow`).

### Page templates
- `IndexTemplate` (header band → optional toolbar slot → children) adopted by rentals, furniture, catering, assistant (with `container="none"` inside its own PageContainer so the router-back button keeps its slot above the header), tutors, book-stores, student-support hub. Each list's search/filter/sort state and copy are untouched; lists now compose shared `FilterBar` (the 6 duplicated sticky bars) and shared `EmptyState` (all 6 empty states, rentals keeps its dashed panel look).
- `DetailTemplate` adopted by all 6 detail pages: back-link slot built from `backHref`/`backLabel` (same outline button + arrow, inlined SVG in-template), one Card shell, media zone (`top` carousel for house/furniture/catering/book-store; `side` portrait column for assistant/tutor), info children moved verbatim, footer action row passed through. Media extraction was scripted and verified against the source blocks.
- Home: `page.tsx` is now a bare stack of sections. Hero rebuilt as `Section lg` + 12-col split (text 6 / media 6 on lg, media-first stacked mobile as before). Portfolio = inset `Section`, reviews = base `Section`, CTA = base `Section` containing the brand-tier card. SectionHeaders carry the same strings.
- Planner: `PageContainer wide` + `SectionHeader as=h1`; form card and result stack now form a `lg:grid-cols-2` grid (stacked, form-first, on mobile). The `onSubmit` handler, zod schema and `generatePlan` call are byte-identical (verified by block comparison in the migration script and by empty logic-diff grep).
- Services page/component migrated: `PageContainer` shell, `SectionHeader`, service cards on `ListingCard` + `IconChip`; the rent card's `onClick` behaviour preserved via a new `ListingCard.onClick` passthrough (caught and fixed during migration).

### Component consolidation
- New `src/components/cards/shared.tsx`: `EntityCardLink`, `ListingCard`, `MediaFigure`, `AvatarFigure`, `RatingBadge`, `StarRow`, `IconChip`. All 6 entity cards migrated preserving fields, hrefs, alt text, `data-ai-hint`, aria-labels and copy (person cards use the avatar variant; rating badges deduped via `RatingBadge`, including house card's aria-label).
- Orphans: grep audit before refactoring showed every component referenced; nothing was orphaned by the refactor and nothing was deleted. New files reduce future duplication rather than adding dead code (all are used: usage counts below).

## Counts (before → after)

| Metric | Before | After |
|---|---|---|
| Literal Tailwind `container` class in app/components (excl. ui/) | 22 | 0 |
| Sticky toolbar shell definitions | 6 copies | 1 (`FilterBar`, 6 usages) |
| Empty-state markups | 6 variants | 1 (`EmptyState`, 6 usages) |
| Page-level vertical padding values (src/app) | py-8 ×7, py-10 ×9, py-12 ×16, py-16 ×1 (+ sm: variants) | none (section tokens own padding; remaining py-6 ×3 are large CTA buttons) |
| `IndexTemplate` users | 0 | 7 pages |
| `DetailTemplate` users | 0 | 6 pages |
| `EntityCardLink` users | 0 | 8 components (6 entity cards, services, student hub) |
| Entity-card Link/Card/media/rating chrome definitions | 6 bespoke | 1 shared base |

## Invariance evidence

- Zero diff vs master: `src/lib/**` (data.ts, placeholder-images), `public/**`, `src/app/icon.svg`, `src/app/apple-icon.png`, `src/app/favicon.ico`, `src/components/logo-mark.tsx`, `next.config.ts`, `src/ai/**`, `src/app/robots.ts`, `src/app/sitemap.ts`, metadata object in `layout.tsx`.
- Copy audit (scripted, `/tmp/opencode/copy-audit.py`): for every changed .tsx, master vs worktree token multisets compared after stripping import lines and all className values. Result: zero prose/copy tokens removed or added in any file. All deltas are JSX structural tokens (div/section/Card/Link/Button/Image/Star/Badge/prop names) now owned by shared components, rating formatting moved into `RatingBadge`/`StarRow` (same `toFixed(1)` output and aria-labels), footer link-class const extraction, and button size tokens. This is the audit HEAD can re-run.
- Planner: `git diff master` grep for onSubmit/formSchema/generatePlan/zodResolver changes = empty.
- Ban grep on touched files: no `bg-gradient`, `backdrop-blur`, `text-transparent`, `border-l-*`, `yellow-500`.

## Verification evidence

- Foreground `npm run build`: PASS twice (18/18 routes, identical route set). First build's screenshots caught one regression (CTA card rendered white: `.surface-brand` in the components layer loses to Card's `bg-card` utility), fixed to explicit `bg-primary text-primary-foreground` utilities on that Card and rebuilt; Section's `brand` tier remains for plain elements.
- `npm run typecheck`: 52 errors = baseline. (One transient 53rd error from a new lucide import in `detail-template.tsx` was fixed by inlining the arrow SVG; net parity restored and verified.)
- Smoke on production build: all 16 app routes HTTP 200.
- Screenshots viewed by agent (`/tmp/opencode/skel-shots/`): home desktop full-page (light + dark after CTA fix), rentals desktop + mobile, top-media detail desktop, side-media detail desktop + mobile, planner desktop + mobile + dark. Playwright measured **0 console errors** and **0px horizontal overflow** at 1440 and 390 widths in every shot. Tap targets: default/icon buttons and inputs now 44px; FilterBar stacks cleanly on mobile with full-width actions.
- A11y carried over: single `main#main-content` landmark, skip link, heading order (H1 via SectionHeader on index/planner/home; detail CardTitle divs unchanged), alt/aria/live regions untouched, focus rings retained; color tokens unchanged from PR #5 so AA pairings carry over (no new pairings except inset footer/portfolio surfaces already in use).

## Blockers / follow-ups for HEAD

- None blocking. HEAD: review PR #7 diff + screenshots, merge, deploy, tester retest including one `/planner` AI submit (the two-column skeleton was verified structurally and visually, but the live Genkit submit still needs its deployed end-to-end check).
- Known cosmetic note: on desktop the planner's right column is empty until a plan/error/loading state renders (by design — form first, results appear beside it). Revisit only if user feedback finds the empty column distracting.
