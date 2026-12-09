# Completion — impeccable UI rebuild

- Branch: `feat/ui-rebuild-impeccable`
- PR: https://github.com/ASAYMAN69/newcity/pull/5
- Commit: 336da00 (code + PRODUCT.md + DESIGN.md) + this completion commit
- Status: DONE. Build PASS, typecheck 52 (unchanged pre-existing baseline), all routes smoke 200, screenshots viewed by agent.

## Methodology

Impeccable skill loaded first; `load-context.mjs` reported no PRODUCT.md/DESIGN.md, so the teach flow ran from repo + HEAD evidence (register: **brand**; users/purpose/personalities derived from codebase and HEAD direction, recorded in `PRODUCT.md`). Brand register reference loaded; absolute bans and both category-reflex checks applied throughout.

## Scene sentence (forces theme)

A family arriving in Dhaka with two suitcases, standing in a bright flat lobby at noon, tired and hopeful on their phone, needs to find a home they can picture living in before evening. Sunlit paper by day; lamplit warm espresso by night. Light-first, dark as evening indoors, never midnight blue.

## Color strategy and reflex check

- First-order reflex rejected: housing/relocation normally draws white + teal/blue (the previous schema) or navy + gold. Neither used.
- Second-order reflex rejected: editorial cream + display serif + mono labels. Not used.
- Chosen lane: hand-painted Dhaka rickshaw signage / terracotta brick. **Committed** strategy (terracotta carries prices, links, primary buttons, ratings, and the one drenched CTA block) on ochre-tinted warm paper neutrals (hue ~36, chroma-tinted, no #000/#fff), marigold accent for punctuation (hero underline, star fills, selection).
- Tokens (HSL channels in `src/app/globals.css`): light primary `13 68% 40%`, accent `37 88% 50%`, background `36 48% 95.5%`, foreground `22 32% 17%`; dark primary `15 72% 62%`, accent `37 88% 58%`, background `22 22% 11%`, foreground `36 42% 90%`. Radius token 0.75rem → 0.5rem.
- Contrast computed from tokens (actual algorithm run): light fg/bg 12.9, muted-fg/bg 5.9, primary-fg/primary 5.8, primary/bg 5.6; dark fg/bg 14.0, muted-fg/bg 8.9, primary-fg/primary 5.7, primary/bg 5.9. All AA in both themes. `PRODUCT.md`/`DESIGN.md` carry the full table.

## Typography rationale

Brand voice words: sunlit, tactile, neighbourly (physical objects: apartment noticeboard, hand-painted sign). Reflex fonts (Fraunces, Inter, DM Sans, Instrument, Space Grotesk, Lora, Playfair…) rejected per brand register ban list.

- Display: **Bricolage Grotesque** via `next/font/google` (`--font-display`): characterful grotesque with hand-made energy; applied to all h1–h4 (CSS base rule) and `CardTitle`.
- Body: **Hind Siliguri** via `next/font/google` (`--font-body`, latin + bengali subsets): humanist, warm, and natively renders the Bengali taka sign ৳ used in every price (verified in screenshots). Inter <link> tags removed from `layout.tsx`; metadata object untouched.

## Per-area summary (presentation only)

- **Tokens/fonts shell**: `globals.css`, `tailwind.config.ts` font families, `layout.tsx` font loading, `ui/card.tsx` (rounded-lg, flat, headline titles), `ui/button.tsx` (ghost/outline hover now warm secondary instead of solid accent).
- **Home**: hero gradient-text span → solid terracotta with marigold underline; radial backdrop washes and image gradient overlay removed; image framed with plain border, rounded-lg. Portfolio band → warm secondary panel, flat stat cards. Reviews: synthetic italic removed (body font has no true italic), stars marigold. CTA: gradient → solid drenched terracotta (the one committed surface).
- **Listings (rentals/catering/furniture/assistant/tutors/book-stores)**: all cards flat (no shadow-lift hover; hover = terracotta border + photo zoom), rounded-lg, marigold stars; sticky filter bars solid `bg-card` (glass blur removed); detail pages flat with warm muted footers and `text-primary` prices.
- **Planner**: form/result cards flat; recommendation reason side-stripe `border-l-2` (absolute ban) → rounded secondary tint block; gradient headline → solid primary. Form schema, submit handler, and result rendering logic untouched.
- **Header/footer/services**: solid header (no blur), solid terracotta wordmark in display font, sand-square icon chips replacing bubbly circles, footer warm secondary band.

## Invariance evidence

- `git diff` name list contains only presentation files (page/component classNames, `globals.css`, `layout.tsx` font wiring, `ui/button|card`, `tailwind.config.ts`) plus new `PRODUCT.md`/`DESIGN.md`.
- Zero diff: `src/lib/data.ts`, `src/lib/placeholder-images.ts`, `public/**` (incl. all images), `src/app/icon.svg`, `src/app/apple-icon.png`, `next.config.ts`, `src/app/robots.ts`, `src/app/sitemap.ts`, `src/ai/**`.
- Copy audit: removed lines outside class/token/font-link lines = none (scripted diff filter); all JSX text strings, hrefs, handlers, and data bindings unchanged. Route set from build output identical to before (18 routes + icons).
- Ban audit: `grep bg-gradient|backdrop-blur|text-transparent|border-l-` over app/components (excluding untouched shadcn primitives, which reskin via tokens) returns nothing.

## Verification evidence

- `npm run typecheck`: 52 errors, identical count to pre-change baseline.
- `npm run build` (foreground, production): PASS, 18/18 static pages, route table unchanged.
- Smoke on production server (port 9102): `/`, `/services`, `/rentals`, `/rentals/1`, `/catering`, `/catering/1`, `/furniture`, `/furniture/1`, `/assistant`, `/assistant/1`, `/student-support`, `/student-support/tutors`, `/student-support/tutors/1`, `/student-support/book-stores`, `/student-support/book-stores/1`, `/planner`, `/robots.txt`, `/sitemap.xml`, `/icon.svg` — all HTTP 200.
- Screenshots captured and **viewed by the agent**: `/tmp/opencode/ui-rebuild-shots/` (home desktop/mobile/dark, rentals desktop/dark/mobile, planner desktop, detail desktop, services desktop, home full-page). Findings: warm paper + terracotta + marigold coherent in both themes; ৳ renders correctly; CTA reads as the single drenched block; no overflow or broken imagery (one lazy card image blank in first rentals shot, loaded on re-check/dark shot — pre-existing lazy loading, not a regression).
- Note: an earlier orphaned background build was killed and re-run in the foreground; the passing build above is the foreground run.

## Blockers / follow-ups for HEAD

- None blocking merge. Redeploy + retest (incl. one /planner AI submit) per HEAD process.
