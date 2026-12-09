# Design

Visual system captured in the 2026-12-09 impeccable rebuild (branch `feat/ui-rebuild-impeccable`). Tokens live in `src/app/globals.css` as HSL channels consumed by `tailwind.config.ts`; fonts load via `next/font/google` in `src/app/layout.tsx`.

## Scene sentence

A family arriving in Dhaka with two suitcases, standing in a bright flat lobby at noon, tired and hopeful on their phone, needs to find a home they can picture living in before evening. Sunlit paper by day; lamplit warm espresso by night.

## Color strategy

Committed, with one drenched moment. Warm paper neutrals tinted toward ochre (hue ~36), terracotta primary (hue ~13) carries prices, links, and the CTA block, marigold accent (hue ~37) punctuates ratings and underlines. Reference lane: hand-painted Dhaka rickshaw signage and terracotta brick, deliberately not the teal/blue "housing" reflex, not navy/gold finance, not editorial cream.

### Tokens (HSL channels)

| Token | Light | Dark |
|---|---|---|
| background | 36 48% 95.5% | 22 22% 11% |
| foreground | 22 32% 17% | 36 42% 90% |
| card | 38 55% 98% | 22 20% 15% |
| primary | 13 68% 40% | 15 72% 62% |
| primary-foreground | 38 60% 97% | 22 40% 12% |
| secondary | 34 42% 86% | 24 18% 21% |
| muted | 36 38% 89% | 24 18% 21% |
| muted-foreground | 26 28% 36% | 32 22% 72% |
| accent | 37 88% 50% | 37 88% 58% |
| accent-foreground | 24 45% 14% | 24 45% 13% |
| destructive | 8 62% 42% | 8 65% 58% |
| border / input | 33 32% 79% | 26 16% 27% |
| ring | 13 68% 40% | 15 72% 62% |
| radius | 0.5rem | 0.5rem |

Contrast (computed, HSL to relative luminance): light fg/bg 12.9, muted-fg/bg 5.9, primary-fg/primary 5.8, primary/bg 5.6; dark fg/bg 14.0, muted-fg/bg 8.9, primary-fg/primary 5.7, primary/bg 5.9. All text pairs AA in both themes.

## Typography

- Display/headline: **Bricolage Grotesque** (600-800) via `--font-display`. Characterful grotesque with hand-made energy; headlines step ≥1.25x.
- Body: **Hind Siliguri** (400-700) via `--font-body`. Humanist, warm, and natively covers the Bengali taka sign ৳ used in every price. No Inter.
- Headings carry `font-headline`; `CardTitle` defaults to it. Body line length capped by existing `max-w-2xl` intros (≤65ch).

## Components & layout

- Flat cards: 1px warm border, no drop shadows, `rounded-lg`; hover deepens the border and nudges the photo, never lifts into blur. Cards exist because listings genuinely are cards; no nested cards.
- Solid sticky header and filter bars (no backdrop blur glass).
- Icon chips: warm sand squares (`rounded-lg bg-secondary`), terracotta glyphs.
- The CTA section is the single drenched surface: solid terracotta both themes.
- Absolute bans enforced: no gradient text, no side-stripe borders, no decorative glass, no hero-metric template, no em dashes in new copy (no copy changed at all in the rebuild).

## Skeleton v3 (structural refactor, 2026-12-09, branch `feat/ui-skeleton-refactor`)

PR #5 changed tokens/fonts/classes. Skeleton v3 rebuilds how pages are put together, to the finest grain, with the same content and behaviour. Written before page work, updated to match final code.

### Layout shell

```
<body> (font-body, bg-background)
  skip-link (sr-only until focus, unchanged)
  div.flex.min-h-screen.flex-col
    Header (sticky solid bar)          -- grid shell: brand | nav | actions
    <main id="main-content">           -- single landmark, unchanged id/tabIndex
      PageContainer (variant)          -- the only container system (see below)
        Section / IndexTemplate / DetailTemplate (per page kind)
    Footer (surface-inset band)
  Toaster
```

- `PageContainer` (`src/components/layout/page-container.tsx`) replaces all per-page `container mx-auto max-w-* px-4 py-*` divs (22 usages before). Variants: `narrow` = `max-w-shell-narrow` (44rem, forms/planner-adjacent), `default` = `max-w-shell-default` (68rem, details, hub), `wide` = `max-w-shell-wide` (80rem, indexes, home, header/footer). Horizontal padding `px-4 sm:px-6` lives only here. Optional `spacing="page"` adds the page vertical tier (`py-section-sm sm:py-section`); inner sections own their padding otherwise.
- `Section` (`src/components/layout/section.tsx`): `<section>` with explicit slots via props: `id`, surface tier (`base` | `inset` | `brand`), spacing tier (`sm` | `md` | `lg` | `none`), container variant. Home banding uses alternating tiers (hero base, portfolio inset, reviews base, CTA base-with-brand-card) with varied rhythm, never uniform padding.
- `SectionHeader`: eyebrow-free title/description/actions slots (brand register: no repeated tracked-uppercase kickers). `as="h1"` for page titles, `h2` default for sections. Title uses the type token for its level (see scale), description is capped at 65ch (`max-w-[65ch]`), alignment is an explicit prop (center for index bands, left default).

### Spacing system

One scale, no ad-hoc paddings on pages (token keys in `tailwind.config.ts` `spacing`):

| Tier | Token | Value | Used for |
|---|---|---|---|
| stack tight | `gap-2/3/4` (default scale) | 0.5–1rem | inside cards, toolbars |
| stack | `gap-6/8` | 1.5–2rem | grids, form fields |
| section-sm | `py-section-sm` | clamp(2.5rem, 5vw, 3.5rem) | page top/bottom, footer |
| section | `section` | clamp(3.5rem, 7vw, 5.5rem) | home bands, page padding ≥sm |
| section-lg | `section-lg` | clamp(4.5rem, 9vw, 7rem) | hero |

Page-level vertical padding comes only from `PageContainer spacing="page"` or `Section` tiers. Legacy scatter (`py-8`, `py-12`, `py-20`, one-off `mt-*` on page wrappers) is removed on migrated surfaces; component-internal spacing (card padding `p-4/p-6`, form stacks) stays on the default scale.

### Type scale (fluid tokens, `fontSize` in tailwind config)

| Token | Size | Leading/Weight | Slot |
|---|---|---|---|
| `text-display` | clamp(2.75rem, 5.5vw+1rem, 4.5rem) | 1.05 / 700 | home hero H1 |
| `text-h-page` | clamp(2.25rem, 4vw+0.75rem, 3.25rem) | 1.08 / 800 | page H1 (SectionHeader `as=h1`), person detail names |
| `text-h-section` | clamp(1.75rem, 3vw+0.5rem, 2.5rem) | 1.15 / 700 | section H2, detail titles |
| `text-h-card` | 1.5rem | 1.2 / 700 | `CardTitle` default (ui/card) |
| `text-price` | 1.75rem | 1.15 / 700 | detail price block |
| eyebrow | 0.8125rem, tracking 0.08em | 1.4 / 600 | reserved; not used as repeated section grammar |
| body | Hind Siliguri 1rem | prose ≤65ch | descriptions via `max-w-[65ch]` |

Hierarchy steps are ≥1.25× between display/page/section/card. All headings keep `font-headline` (globals base rule + CardTitle).

### Surface system

Flat bordered surfaces (PR #5 direction) systematized into tiers. Elevation never comes from shadows.

| Tier | Classes | Use |
|---|---|---|
| base | `bg-background` | page ground |
| raised | `bg-card border` (Card default, `.surface-raised`) | cards, toolbars, popovers |
| inset | `bg-secondary/50` (`.surface-inset`) | portfolio band, footer, detail footers (`bg-muted/50` retained where already paired) |
| brand | `bg-primary text-primary-foreground` (`.surface-brand`) | the single CTA card |
| ghost | transparent + border | outline buttons, search inputs on raised bars |

Radius: one scale from `--radius` (lg 0.5rem, md −2px, sm −4px); literal `rounded-xl/2xl/3xl` banned on migrated surfaces (avatars stay `rounded-full`). Focus: global `:focus-visible` ring token (`--ring`) plus component `focus-visible:ring-2` on card links; no surface may remove it.

### Motion system

Tokens in tailwind config: `ease-expo` = `cubic-bezier(0.16, 1, 0.3, 1)` (ease-out-expo, no bounce/elastic), durations `duration-motion-fast` (150ms, color/border), `duration-motion` (250ms, card hover/press), `duration-motion-slow` (400ms, image zoom). Patterns: hover = border deepens to primary (never shadow lift or translate on cards); media zoom stays `motion-safe:`-gated scale on the image only; buttons may scale `motion-safe:hover:scale-[1.03]` (hero/CTA only). `prefers-reduced-motion` global guard in globals.css retained; layout properties are never animated.

### Page templates

- `IndexTemplate` (`src/components/layout/index-template.tsx`): `PageContainer` + `SectionHeader as=h1` (title/description/actions slots) + optional `toolbar` slot + children. Used by rentals, furniture, catering, assistant, tutors, book-stores, student-support hub. Each list keeps its own search/filter/sort state and renders its sticky bar through the shared `FilterBar` (same shell classes the six copies shared: sticky `top-16`, raised surface, `p-4`, `mb-8` via section tier spacing) and its empty state through shared `EmptyState`. Column rhythm per breakpoint is documented on each list grid and otherwise unchanged (rentals 1/2/3/4, person cards 1/2/3/4, catering 1/2/3).
- `DetailTemplate` (`src/components/layout/detail-template.tsx`): `PageContainer default` + back-link slot (built in template from `backHref`/`backLabel`: outline Button + ArrowLeft, same copy) + one `Card` whose anatomy is: media zone, then info children, then footer action row. Two media layouts: `top` (existing carousel, house/furniture/catering/book-store) and `side` (portrait column `md:grid-cols-3`, media 1 / info 2; assistant/tutor). Mobile order: back → media → title/price → about → specs → footer actions. The template owns the Card shell; pages pass media and footer nodes and keep their header/content JSX verbatim as children.
- Home: `page.tsx` is now a plain stack of `Section`s (no `space-y-16`/viewport-height hack). Hero is a 12-column split on `lg` (text 6 / media 6), media-first stacked on mobile (existing `order-first` behaviour kept, now documented). Portfolio = inset band, reviews = base, CTA = base section containing the brand-tier card.
- Planner: `PageContainer wide` + `SectionHeader as=h1`; below, a two-column desktop grid (`lg:grid-cols-2`, form card left, live-region result stack right, stacked on mobile with form first). Form schema, `onSubmit`, and the `generatePlan` call are byte-identical; only wrappers changed.

### Component inventory (Skeleton v3)

| Component | File | Role |
|---|---|---|
| `PageContainer` | `components/layout/page-container.tsx` | narrow/default/wide shell + page spacing |
| `Section`, `SectionHeader` | `components/layout/section.tsx` | band tiers + title slots |
| `FilterBar`, `EmptyState` | `components/layout/filter-bar.tsx` | sticky toolbar shell, unified empty state |
| `IndexTemplate` | `components/layout/index-template.tsx` | index page anatomy |
| `DetailTemplate` | `components/layout/detail-template.tsx` | detail page anatomy (top/side media) |
| `EntityCardLink`, `ListingCard`, `MediaFigure`, `AvatarFigure`, `RatingBadge`, `StarRow`, `IconChip` | `components/cards/shared.tsx` | shared card base for all 6 entity cards + services/hub chips |
| `LogoMark` | `components/logo-mark.tsx` | exact user tower (unchanged in v3) |

Entity cards keep every field, alt text, `data-ai-hint`, href and aria-label; only their Link/Card/media/rating chrome comes from the shared base. Person cards (assistant/tutor) use the avatar variant; house/furniture/catering/book-store use media-top. `RatingBadge` dedupes the star+value badge repeated in 4 cards; `StarRow` dedupes the 5-star row in reviews (and fixes its leftover `yellow-500` to the marigold accent token).

### Header / footer skeleton

Desktop header is a 3-column grid (`auto 1fr auto`): brand left, nav + theme action grouped in the flexible cell (`justify-self-end`, as before); one shared shell width (`max-w-shell-wide`, `px-4 sm:px-6` via PageContainer) replaces the duplicated mobile/desktop `container` divs. Mobile keeps its 3-cell anatomy (menu | brand | toggle) and sheet content/behaviour verbatim. Footer: 12-column grid on `md` (brand 4 / services 3 / about 2 / follow 3), stacked on mobile, inside `PageContainer wide`; logo, wordmark, every link href and copy string unchanged.

### Responsive + a11y rules (v3)

Breakpoints audited at 390/768/1024/1440 (no horizontal overflow). Tap targets: default/icon buttons and text inputs/select triggers are 44px (`h-11`) after the ui token pass. One H1 per page on index/planner/home surfaces (SectionHeader `as=h1`); detail entity names remain `CardTitle` divs exactly as before (pre-existing heading structure, unchanged). Landmarks preserved: single `main#main-content`, header/footer elements, nav aria-labels. Alt text, aria-labels, live regions: untouched. Contrast: tokens unchanged from PR #5 (verified AA pairings carry over; no new color pairings introduced except surface tiers already contrast-checked).
